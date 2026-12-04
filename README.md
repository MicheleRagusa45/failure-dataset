# Failure Dataset

This repository contains 1,000 sentences extracted from patents related to electrically driven pumps. Each sentence is manually annotated as **Failure** if it describes a failure mode of the object, and **Non-failure** otherwise.

## Repository structure

```text
dataset/
├── failure_gold.csv
└── inspect_dataset.py
```

## Dataset fields

| Field | Description |
| --- | --- |
| `id` | Sentence record identifier |
| `code` | Patent publication identifier |
| `sentence` | Patent sentence |
| `failure` | `1` = Failure; `0` = Non-failure |

## Use

Open `dataset/failure_gold.csv` with a spreadsheet program or load it in Python:

```python
import csv

with open("dataset/failure_gold.csv", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

print(f"Number of sentences: {len(data)}")
```

To print the label counts, run:

```sh
python3 dataset/inspect_dataset.py
```

## Reuse

No reuse license has been assigned. Please contact the dataset authors for permission before reusing or redistributing it. Check the applicable terms for the source patent text.
