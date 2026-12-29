

# Agent Setup — Track 2

## Requirements

- Python 3.10 or later
- Dependencies specified in the recruitment kit's `requirements.txt`

## Setup

Install the required dependencies from the recruitment kit root:

```bash
python3 -m pip install -r requirements.txt
```

## Running the Agent

From the Track 2 directory, run:

```bash
python3 starter/run_demos.py
```

The agent implementation is located in `starter/decision.py`.

## Evaluation

Run the independent evaluation script:

```bash
python3 tests/evaluate.py
```

Run the ablation experiment:

```bash
python3 tests/ablation.py
```

Generated demo results are stored in `outputs/`.

