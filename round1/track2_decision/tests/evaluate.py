import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "outputs"
SCENARIOS = ROOT / "scenarios.json"

scenarios = json.loads(SCENARIOS.read_text())
scenario_ids = [s["id"] for s in scenarios]

total = len(scenario_ids)
executed = 0
valid_format = 0
missing = []
actions = Counter()

for scenario_id in scenario_ids:
    path = OUTPUTS / f"demo_{scenario_id}.json"

    if not path.exists():
        missing.append(scenario_id)
        continue

    result = json.loads(path.read_text())

    if result.get("status") != "ok":
        continue

    executed += 1

    decision = result.get("output", {}).get("decision", {})
    problems = decision.get("format_problems", [])

    if not problems:
        valid_format += 1

    action = decision.get("action", {}).get("action", "UNKNOWN")
    actions[action] += 1

print("EVALUATION RESULTS")
print("------------------")
print(f"Total scenarios: {total}")
print(f"Successfully executed: {executed}/{total}")
print(f"Execution success rate: {executed / total * 100:.1f}%")
print(f"Valid action formats: {valid_format}/{total}")
print(f"Missing output files: {len(missing)}")

if missing:
    print("Missing:", missing)

print("\nAction distribution:")
for action, count in actions.items():
    print(f"{action}: {count}")