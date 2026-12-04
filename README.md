# Labeled Failure Dataset for Pump Patent Sentences

This repository contains 1,000 sentence-level records annotated for whether a sentence describes a failure in the pump-patent analysis dataset accompanying the associated research paper.

## Files

- `failure_gold.csv` — the labeled dataset.
- `scripts/inspect_dataset.py` — a small Python example to load the CSV, summarize labels, and select labeled examples.

## Data fields

| Field | Meaning |
| --- | --- |
| `id` | Dataset record identifier. |
| `code` | Patent publication identifier associated with the sentence. |
| `sentence` | Sentence being classified. |
| `failure` | Binary annotation: `1` indicates a failure-related sentence; `0` indicates otherwise. |

## Quick start (Python)

Requires Python 3.9 or later. No third-party packages are needed.

```python
import csv
from collections import Counter

with open("failure_gold.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"Records: {len(rows)}")
print("Label counts:", Counter(row["failure"] for row in rows))

# Show a few positive examples
for row in (r for r in rows if r["failure"] == "1"):
    print(row["code"], row["sentence"])
    break
```

Run the included summary script from the repository root:

```sh
python3 scripts/inspect_dataset.py
```

## Data summary

- Records: 1,000
- Label `0`: 895
- Label `1`: 105
- Empty fields: none in the distributed CSV

The `code` values are public patent publication identifiers. The sentences are excerpts from patent documents. The annotations are dataset annotations. Please check the applicable source-document terms and the paper's data statement before reusing or redistributing the content.

## Citation

For anonymous peer review, cite the associated manuscript using the citation format required by the venue. Replace this section with the final paper citation and DOI after the review process, if applicable.

## License and reuse

No reuse license has been assigned to this dataset. Until the authors add a license and confirm rights to redistribute all included text, contact the authors for permission before reuse or redistribution. Public availability of a source patent does not automatically grant a license to this compiled dataset or its annotations.

## Anonymous review note

This repository is prepared as a standalone dataset artifact. Before submitting it for double-blind review, inspect the GitHub account profile, repository settings, commit metadata, CSV contents, and any linked files for identifying information. A separate account does not guarantee anonymity, and venue-specific artifact rules take precedence.
