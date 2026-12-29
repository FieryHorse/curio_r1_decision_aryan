

# Development Log — Track 2

## 1. Initial Setup
- Reviewed the supplied scenarios, observations, and prior-experience data.
- Examined the starter code and expected action format.
- Set up the Python development environment.

## 2. Initial Implementation
- Implemented mission parsing to extract goals, evidence, constraints, and finish conditions.
- Added object detection and relationship verification.
- Implemented basic action selection and action-budget handling.

## 3. Improving Decision Making
- Added prior-experience handling to use previously successful and failed movements.
- Added current-run memory to avoid repeating unsuccessful movements.
- Introduced exit prioritisation using environmental clues.
- Added handling for kitchen restrictions and potential dead ends.

## 4. Debugging and Testing
- Fixed issues in the decision-making logic and exit-prioritisation order.
- Ran the supplied demonstration scenarios repeatedly.
- Verified that all 7 required and 4 optional scenarios passed.

## 5. Final Status
- All 11 supplied scenarios pass.
- README, DECISIONS.md, architecture.md, and writeup.md have been prepared.
- Further evaluation, including ablation testing, remains to be completed.

