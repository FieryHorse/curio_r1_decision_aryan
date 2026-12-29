
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "starter"))
sys.path.insert(0, str(ROOT.parent.parent / "common"))

from decision import decide, check_format

scenarios = json.loads((ROOT / "scenarios.json").read_text())

prior_data = json.loads(
    (ROOT / "prior_experiences.json").read_text()
)
prior = {e["id"]: e for e in prior_data}

full_valid = 0
ablated_valid = 0
changed_actions = 0

print("ABLATION STUDY")
print("----------------")

for sc in scenarios:
    experiences = [
        prior[i] for i in sc["prior_experience_ids"]
    ]

    full = decide(
        sc["instruction"],
        sc["current_observation"],
        experiences,
        sc["current_run_memory"]
    )

    ablated = decide(
        sc["instruction"],
        sc["current_observation"],
        [],
        sc["current_run_memory"]
    )

    full_problems = check_format(
        full["action"], sc["current_observation"]
    )

    ablated_problems = check_format(
        ablated["action"], sc["current_observation"]
    )

    if not full_problems:
        full_valid += 1

    if not ablated_problems:
        ablated_valid += 1

    if full["action"] != ablated["action"]:
        changed_actions += 1

    print(f"\n{sc['id']}")
    print("Full:", full["action"])
    print("Without prior:", ablated["action"])

print("\nSUMMARY")
print("----------------")
print(f"Full agent valid formats: {full_valid}/{len(scenarios)}")
print(f"Ablated agent valid formats: {ablated_valid}/{len(scenarios)}")
print(f"Scenarios with changed actions: {changed_actions}/{len(scenarios)}")
