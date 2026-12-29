# Curio Round 1 — Track 2: Decision Making

## Overview

A rule-based decision-making agent that interprets missions, evaluates observations, uses prior experiences, and selects actions while respecting constraints.

## Requirements

- Python 3.10+
- Dependencies listed in the recruitment kit's `requirements.txt`

## Setup

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_REPOSITORY_FOLDER>
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Run the demos

Navigate to the Track 2 folder:

```bash
cd round1/track2_decision
python3 starter/run_demos.py
```

The runner executes the supplied scenarios and generates demonstration results in `outputs/`.

## Results

The agent currently passes all 11 supplied scenarios (7 required and 4 optional).

## Architecture and design

The agent uses a rule-based decision-making system. It parses missions, checks detected objects and spatial relationships, uses historical and current-run experiences, and selects actions based on constraints and available evidence.

See the architecture diagram and design discussion in the accompanying write-up.

See [architecture.md](architecture.md) for the agent architecture diagram.

## Model and tool choice

The agent uses Python-based rules for deterministic decision-making. No external language model is required at runtime.

## Demo recording

[Watch the demo recording](https://drive.google.com/file/d/1W1kEr5IVP6uuXA1lhxDF-1g6A76qmepk/view)
