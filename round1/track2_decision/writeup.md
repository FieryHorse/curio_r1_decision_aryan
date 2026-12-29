

# Track 2: Decision-Making Agent

## 1. Approach

I developed a rule-based decision-making agent in Python. The agent takes a mission instruction, the current environment observation, prior experiences, and current-run memory as inputs.

The decision process has several stages:

1. **Mission parsing:** Extracts the goal, required evidence, constraints, finish condition, and missing or ambiguous information from the instruction.
2. **Observation analysis:** Identifies relevant objects and checks relationships between them, such as whether a cup is next to a saucer.
3. **Constraint checking:** Uses environmental clues to avoid actions that violate mission restrictions.
4. **Experience-based decisions:** Uses prior experiences and current-run memory to avoid known dead ends and previously unsuccessful movements.
5. **Action selection:** Chooses an appropriate action based on the available evidence, possible exits, and remaining action budget.

The agent uses explicit rules rather than an external language model at runtime. This makes its decisions predictable and easier to inspect.



## 2. Results

The agent was tested using the 11 supplied scenarios:

- Required scenarios: 7
- Optional scenarios: 4
- Scenarios passed: 11
- Scenarios failed: 0
- Overall pass rate: 100%

The implementation successfully handled the supplied decision-making scenarios, including object identification, relationship verification, constraint handling, exploration, and action-budget management.

These results demonstrate that the agent handles the provided test cases successfully. However, they do not guarantee equivalent performance on unseen environments or instructions.



## 3. Evaluation Metrics

The following metrics can be used to evaluate the agent:

1. **Scenario success rate:** Percentage of scenarios in which the agent selects the expected action.
2. **Action validity:** Whether the selected action follows the required output format and belongs to the permitted action set.
3. **Constraint compliance:** Whether the agent avoids actions that violate mission constraints.
4. **Evidence correctness:** Whether the agent verifies the required objects and relationships before taking an action.
5. **Action efficiency:** Number of actions used to complete a mission, compared with the available action budget.

The supplied scenario runner was used to verify the agent's behaviour. All 11 supplied scenarios passed.





## 4. Ablation Study

An ablation experiment was conducted to examine the contribution of prior experiences.

Two configurations were compared:

- **Full agent:** Uses the supplied prior experiences and current-run memory.
- **Ablated agent:** Uses an empty list of prior experiences while keeping current-run memory and all other decision-making logic unchanged.

Both configurations were evaluated on the same 11 scenarios.

### Results

| Metric | Full agent | Ablated agent |
|---|---:|---:|
| Valid action formats | 11/11 | 11/11 |
| Invalid action formats | 0 | 0 |

The selected action was identical in all 11 scenarios. Therefore, removing prior experiences resulted in zero changed actions.

### Discussion

Prior experiences did not measurably affect action selection on the supplied test set. This suggests that the current observations and decision-making rules were sufficient to produce the same decisions in these scenarios.

However, this does not establish that prior experiences are unnecessary. Additional scenarios involving previously encountered dead ends or conflicting movement experiences would help evaluate their contribution more thoroughly.





## 5. Failure Cases and Limitations

Although the agent passed all supplied scenarios, it has some limitations.

### Failure Case 1: Incomplete Object Detection

If the environment fails to detect a saucer or its relationship with a cup, the agent may not recognise that the required evidence is available. It may choose to inspect the object instead of completing the mission.

**Possible improvement:** Introduce better handling of incomplete observations and uncertainty.

### Failure Case 2: Unrecognised Environmental Clues

The agent relies on predefined object labels and text patterns to identify restrictions. If a kitchen restriction is communicated through an unfamiliar sign or an unexpected environmental clue, the agent may fail to recognise it.

**Possible improvement:** Make mission and environmental clue parsing more flexible.

### Failure Case 3: Unfamiliar Environment Layout

The exploration strategy uses known object types, previous experiences, and exit priorities. In an unfamiliar layout, these clues may be insufficient or misleading, potentially causing inefficient exploration or a missed route.

**Possible improvement:** Introduce more systematic exploration and better tracking of visited locations.

These cases highlight the limitations of relying on predefined rules and structured observations.



### Measured Results

An independent evaluation script was created in `tests/evaluate.py`.

The evaluation produced the following results:

| Metric | Result |
|---|---:|
| Total scenarios | 11 |
| Execution success | 11/11 (100%) |
| Valid action formats | 11/11 (100%) |
| Missing output files | 0 |

The action distribution was:

- MOVE_TO_ADJACENT_LOCATION: 9
- INSPECT: 2

These measurements verify successful execution and output formatting. They do not independently establish semantic decision correctness.

