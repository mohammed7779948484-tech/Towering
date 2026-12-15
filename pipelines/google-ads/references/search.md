# Search pilot — from query to destination

## Research
Collect seeds from the selected service and customer vocabulary. Try Arabic variants, the city and only served areas, problem language, buying modifiers and relevant English queries. Review the [Ads Transparency Center](https://adstransparency.google.com/) and public landing pages by date and market. Treat observed creative as positioning evidence. Never infer spend, targeted keywords or profitability from duration.

In [Keyword Planner](https://support.google.com/google-ads/answer/7337243) set geography, time range, language and network explicitly. Compare service and website seeds. Capture search volume as shown and historical bid estimates in SAR. Keep unavailable values blank. For manual seeds record the collection date and label source as seed. Use unwrapped keyword text, exact or phrase match, one of keep / exclude / hold, and explain each decision. Only keep rows appear as positive keywords in the build.

## Riyadh language and competition
Keep the raw customer wording and a separate canonical intent. Compare formal and colloquial seeds such as «جلي الرخام», «تلميع رخام» and «كم سعر جلي الرخام بالمتر». Treat these as hypotheses until observed. Collect anonymized sales wording where authorized, local suggestions, Planner estimates and later the visible terms report. Use valid service areas only. Protect price and booking intent when testing negatives.

In competitors.md record each competitor's domain, date, market, observed offer, page evidence, contact path and gaps. Separate direct observations from hypotheses. Choose one differentiator supported by Towering evidence and one test. Revisit after enough qualified enquiries. Do not copy claims or count an ad click as a lead.

## Build format
Use the [campaign template](../_templates/revision/campaign.yaml). Quote strings that YAML could parse as booleans, dates or numbers. Use an exact group ID as its Ads name. Each keyword is a mapping like `{text: "جلي رخام بالرياض", match: exact}`. Each sitelink has text and url. Use flat string lists for callouts, headlines, descriptions and protected phrases. Quote negatives as YAML strings including brackets for exact or internal double quotes for phrase. Put a shared exclusion at campaign level only after checking every group. Example scope, a machine sale query excluded solely from a polishing group.

## Guardrails for the first experiment
- Google Search only. Check partners, Display expansion, location presence, exclusions, schedule, language, auto-applied recommendations and [AI Max](https://support.google.com/google-ads/answer/15910366) including final URL expansion. Use the authorized Saudi account's actual settings. Stop for a currency or time-zone mismatch.
- Start narrow. [Close variants](https://support.google.com/google-ads/answer/9342105) can still match. Keep purchase-intent prices and valid locations protected. [Negative matches](https://support.google.com/google-ads/answer/2453972) require separate variant review. Monitor the visible subset of terms. Test broader targeting separately with reliable outcome data.
- Use [Maximize Conversions](https://support.google.com/google-ads/answer/7381968) with a validated primary event and suitable budget, or a bounded [Maximize Clicks](https://support.google.com/google-ads/answer/6268626) discovery run with CPC cap and end condition. Record the reason, window and stopping criteria. Reassess after conversion delay and learning.
- Review [responsive search ads](https://support.google.com/google-ads/answer/7684791) as combinations. Each headline stands alone. Match service, intent and destination. Prove every claim. Default to unpinned assets. Use callouts and relevant sitelinks only when supported. Disable a conditional asset until visible eligibility, verification and staffing are confirmed.
- Use one relevant HTTPS service path per intent. Verify redirects, mobile behavior, forms, pricing conditions and final domain. Keep a matching title, one clear next action, evidence, scope, access limits and FAQs. Audit actual URLs after any change.
