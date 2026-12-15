# Local tools

Run commands from the repository root with Python 3.10+ and [PyYAML](../requirements.txt). Resolve revision output paths with [layout.py](layout.py). Use [ads.py](ads.py) for records and fingerprinted local checks, [validation.py](validation.py) for campaign rules, [export_editor.py](export_editor.py) for the preview and release, [monitor.py](monitor.py) for snapshot analysis, and [index.py](index.py) for the campaign catalog. [archive.py](archive.py) verifies the private closure and records lifecycle events. [learnings.py](learnings.py) prepares shareable findings and builds the archive and lesson indexes. All writes stay local. The repository [link checker](../../../_tools/links.py) validates navigation.

See [record commands](../campaigns/CONTEXT.md) and [report commands](../references/monitoring.md). Check exit status and read the first line of the applicable check file. Keep operator evidence independent of automated checks.

Run `python pipelines/google-ads/_tools/test_workflow.py` for isolated release, invalidation and localized reporting, archive, restore and redaction regression cases.
