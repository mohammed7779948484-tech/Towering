"""Validate a single Search build against its research and Towering launch policy."""
import csv
from datetime import date
import math
import re
import unicodedata
from urllib.parse import urlsplit

import yaml

from layout import stage_output


def require(condition, message):
    if not condition:
        raise ValueError(message)


class CampaignLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        require(len(mapping) == len(node.value), "duplicate YAML key")
        return mapping


def read_yaml(path):
    data = yaml.load(path.read_text(encoding="utf-8-sig"), Loader=CampaignLoader)
    require(isinstance(data, dict), f"expected mapping in {path.name}")
    return data


def words(text):
    # Screen vocalized Arabic and elongation against the same protected phrase.
    normalized = unicodedata.normalize("NFKC", text.casefold())
    plain = "".join(c for c in normalized if c != "ـ" and not unicodedata.combining(c))
    return re.findall(r"\w+", plain)


def contains(tokens, phrase):
    return any(tokens[i:i + len(phrase)] == phrase for i in range(len(tokens)))


def blocks(negative, query):
    """Conservative screening. Preserve Arabic spelling and do not expand plurals."""
    target, term = words(negative), words(query)
    require(target and re.fullmatch(r'\[[^\[\]"]+\]|"[^"\[\]]+"', negative),
            f"expected [exact] or quoted phrase negative: {negative}")
    if negative.startswith("["):
        return target == term
    return contains(term, target)


def unique_strings(values, label, minimum=0, maximum=None, limit=None):
    require(isinstance(values, list) and len(values) >= minimum, f"too few {label}")
    require(maximum is None or len(values) <= maximum, f"too many {label}")
    seen = set()
    for value in values:
        require(isinstance(value, str) and words(value) and value.strip() == value
                and "\n" not in value, f"invalid {label}")
        key = " ".join(value.casefold().split())
        require(key not in seen, f"duplicate {label}: {value}")
        require(limit is None or len(value) <= limit, f"{label} exceeds {limit}: {value}")
        seen.add(key)


def research(folder):
    selected = set()
    with (folder / "keywords.csv").open(encoding="utf-8-sig", newline="") as stream:
        for n, row in enumerate(csv.DictReader(stream), 2):
            for key in ("group", "keyword", "match", "intent", "source", "location", "decision", "reason"):
                require((row.get(key) or "").strip(), f"keywords.csv line {n}: {key}")
            require(row["decision"] in ("keep", "exclude", "hold"), f"decision line {n}")
            require(row["match"] in ("phrase", "exact"), f"match line {n}")
            require(row["keyword"] == row["keyword"].strip() and words(row["keyword"])
                    and not any(c in row["keyword"] for c in '[]"'), f"raw keyword line {n}")
            date.fromisoformat(row["observed_on"])
            bids = [row[k] for k in ("low_bid_sar", "high_bid_sar")]
            if any(bids):
                low, high = map(float, bids)
                require(0 <= low <= high and math.isfinite(high), f"bid range line {n}")
            if row["decision"] == "keep":
                key = (row["group"], row["keyword"], row["match"])
                require(key not in selected, f"duplicate keep row {n}")
                selected.add(key)
    require(selected, "no selected keywords")
    return selected


def destination(url):
    require(isinstance(url, str), "URL must be text")
    parts = urlsplit(url)
    require(parts.scheme == "https" and parts.netloc in ("towering.sa", "www.towering.sa")
            and parts.path.strip("/") and not re.search(r"\s", url), "check service URL")


def positive(data, key):
    value = data[key]
    require(type(value) in (float, int) and math.isfinite(value) and value > 0,
            f"{key} must be positive")
    return value


def validate_build(revision, *, include_copy=True):
    config = read_yaml(revision / "campaign.yaml")
    for key in ("name", "location", "schedule", "primary_goal"):
        require(isinstance(config[key], str) and config[key].strip(), f"missing {key}")
    require(config["network"] == "google-search" and config["geo"] == "presence"
            and config["ai_max"] is False, "outside pilot targeting policy")
    require(config["currency"] == "SAR" and config["timezone"] == "Asia/Riyadh",
            "review account currency and time zone")
    unique_strings(config["languages"], "languages", 1)
    unique_strings(config["secondary_goals"], "secondary_goals")
    require(config["primary_goal"].casefold() not in ["tel_click", "whatsapp_click"]
            and config["primary_goal"].casefold() not in {s.casefold() for s in config["secondary_goals"]},
            "review primary goal")
    daily = positive(config, "daily_budget")
    require(daily * 30.4 <= positive(config, "monthly_limit") + 0.001, "monthly planning limit exceeded")
    qualified = positive(config, "qualified_rate")
    close = positive(config, "close_rate")
    require(max(qualified, close) <= 1, "use fractions for rates")
    ceiling = positive(config, "allowable_cac") * qualified * close
    if config["bidding"] == "maximize-clicks":
        require(positive(config, "max_cpc") <= ceiling + 1e-9, "CPC above planned ceiling")
    else:
        require(config["bidding"] == "maximize-conversions" and config["max_cpc"] is None,
                "check strategy and remove CPC cap for conversion bidding")
    if include_copy:
        validate_assets(config)
    unique_strings(config["protected"], "protected", 1)
    unique_strings(config["negatives"], "negatives")
    unique_strings([g["id"] for g in config["groups"]], "groups", 1)
    expected = research(stage_output(revision, 2))
    actual = set()
    for group in config["groups"]:
        destination(group["url"])
        if include_copy:
            unique_strings(group["headlines"], "headlines", 3, 15, 30)
            unique_strings(group["descriptions"], "descriptions", 2, 4, 90)
        unique_strings(group["negatives"], "group negatives")
        require(group["keywords"], f"no keywords for {group['id']}")
        for item in group["keywords"]:
            key = (group["id"], item["text"], item["match"])
            require(key in expected and key not in actual, f"unplanned or duplicate keyword {key}")
            actual.add(key)
        targets = config["protected"] + [k["text"] for k in group["keywords"]]
        for neg in config["negatives"] + group["negatives"]:
            require(not any(blocks(neg, q) for q in targets), f"negative conflict: {neg}")
            require(not any(contains(words(neg), words(p)) for p in config["protected"]),
                    f"protected phrase in negative: {neg}")
    require(actual == expected, "selected research keywords missing from build")
    return f"Planning CPC ceiling {ceiling:.2f} SAR"


def validate_assets(config):
    call = config["call_asset"]
    require(type(call["enabled"]) is bool and type(config["message_asset"]) is bool,
            "asset flags must be boolean")
    require(not call["enabled"] or call["hours"].strip(), "call hours missing")
    unique_strings(config["callouts"], "callouts", limit=25)
    unique_strings([link["text"] for link in config["sitelinks"]], "sitelinks", limit=25)
    for link in config["sitelinks"]:
        destination(link["url"])
