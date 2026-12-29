# Design Decisions — Track 2

## 1. Rule-Based Decision Making

A rule-based approach was selected instead of an external language model. The supplied scenarios have structured observations and a limited set of possible actions, making explicit rules practical and predictable.

## 2. Mission Parsing

The mission is parsed into:
- Goal
- Required evidence
- Constraints
- Finish condition
- Missing or ambiguous information

This separates understanding the instruction from selecting an action.

## 3. Object and Relationship Verification

The agent recognises both cups and mugs. It checks detected object relationships and verifies that a cup is next to a saucer before taking a picture.

This prevents the agent from selecting an irrelevant cup merely because it was detected.

## 4. Use of Experience

Prior experiences provide information about successful and failed movements, known dead ends, and useful locations.

Current-run memory is used to avoid repeatedly traversing the same successful route or attempting a direction that recently failed.

## 5. Constraint Handling

Kitchen restrictions are handled using environmental clues, including visible kitchen objects and directional signs.

The agent does not treat arbitrary text in the environment as an instruction that overrides the original mission.

## 6. Exploration Strategy

Exits are prioritised using available clues:
- Routes associated with dining tables receive higher priority.
- Routes that may lead to known dead ends receive lower priority.
- Previous movement experiences help guide route selection.

These are preferences rather than absolute rules.

## 7. Action Budget

The agent checks the remaining action budget and stops when no actions remain.

## 8. Limitations

The current implementation relies on predefined labels, relationships and environmental clues. Unseen layouts, incomplete detections and more complex natural-language instructions may require additional rules.

Future improvements could include more robust mission parsing, better uncertainty handling and systematic evaluation of exploration strategies.
