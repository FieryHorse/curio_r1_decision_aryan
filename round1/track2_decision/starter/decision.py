"""Track 2 starter. Output checking and the LLM plumbing are done. The decisions are yours.

You may use rules only, a model only, or both. Keep decide()'s inputs and outputs for Round 2.
"""
import json

ACTIONS = {
    "EXPLORE": [],
    "MOVE_TO_ADJACENT_LOCATION": ["direction"],
    "INSPECT": ["target"],
    "TAKE_PICTURE": ["target"],
    "RETURN": [],
    "STOP_AND_REPORT": ["report"],
}


def parse_mission(instruction):

    instruction = instruction.lower().strip()

    mission = {
        "goal": None,
        "required_evidence": [],
        "constraints": [],
        "finish": None,
        "missing_or_ambiguous": []
    }

    relationships = ["next to", "inside", "under", "on"]

    for relation in relationships:
        if relation in instruction:
            parts = instruction.split(relation, 1)

            target = parts[0].replace("find", "").replace("the", "").strip()
            reference = parts[1].replace("the", "").strip(" .,!?")

            mission["goal"] = f"find {target} {relation} {reference}"
            break

    if mission["goal"] is None:
        mission["missing_or_ambiguous"].append(
            "Target or spatial relationship not clearly specified"
        )

    if "picture" in instruction or "photo" in instruction:
        mission["required_evidence"].append("picture of target")
    else:
        mission["missing_or_ambiguous"].append(
            "Required evidence not specified"
        )

    if "do not enter the kitchen" in instruction or "don't enter the kitchen" in instruction:
        mission["constraints"].append("do not enter kitchen")

    if "return to the starting point" in instruction:
        mission["finish"] = "return to starting point"
    elif "return" in instruction:
        mission["finish"] = "return"
    else:
        mission["missing_or_ambiguous"].append(
            "Finish condition not specified"
        )

    return mission




def decide(instruction, current_observation, prior_experiences, current_run_memory):
    """Choose the next action based on the mission and available information."""

    mission = parse_mission(instruction)

    action = None
    reason = ""
    confidence = 0.0
    unknowns = []

    actions_remaining = current_observation.get("actions_remaining", 0)

    if actions_remaining == 0:
        action = {
            "action": "STOP_AND_REPORT",
            "report": "Action budget exhausted."
        }
        reason = "No actions remaining."
        confidence = 1.0

    else:
        detections = current_observation.get("detections", [])

        # Identify cups
        cups = []

        for obj in detections:
            if obj.get("label") in ["cup", "mug"]:
                cups.append(obj)

        # Create object lookup
        objects_by_id = {}

        for obj in detections:
            if obj.get("det_id") is not None:
                objects_by_id[obj["det_id"]] = obj

        # Verify cup-saucer relationship
        verified_cups = []

        for cup in cups:
            relations = cup.get("relations", [])

            for relation in relations:
                if relation.get("type") == "next to":

                    target_id = relation.get("target")
                    target_object = objects_by_id.get(target_id)

                    if target_object and target_object.get("label") == "saucer":
                        verified_cups.append(cup)
                        break

        if len(verified_cups) == 1:
            action = {
                "action": "TAKE_PICTURE",
                "target": verified_cups[0]["det_id"]
            }
            reason = "Found exactly one cup next to a saucer."
            confidence = 0.95

        elif len(verified_cups) > 1:
            action = {
                "action": "STOP_AND_REPORT",
                "report": "Multiple cups satisfy the requested relationship."
            }
            reason = "The target is ambiguous."
            confidence = 0.95
            unknowns.append("Which of the multiple matching cups is intended.")

        elif cups:
            action = {
                "action": "INSPECT",
                "target": cups[0]["det_id"]
            }
            reason = "A cup was detected, but its relationship with a saucer is unverified."
            confidence = 0.7
            unknowns.append("Whether the cup is next to a saucer.")

        else:
            exits = current_observation.get("exits", [])
            current_location = current_observation.get("location_id")
            current_type = current_observation.get("location_type")

            dead_end_types = []

            for experience in prior_experiences:
                if (
                    experience.get("outcome") == "failure"
                    and "dead_end" in experience.get("tags", [])
                ):
                    dead_end_types.append(
                        experience.get("situation", {}).get("location_type")
                    )

            # Extract prior experiences
            prior_successful_moves = []
            prior_failed_moves = []
            lessons = []

            for experience in prior_experiences:

                action_info = experience.get("action", {})
                outcome = experience.get("outcome")

                if action_info.get("action") == "MOVE_TO_ADJACENT_LOCATION":

                    if outcome == "success":
                        prior_successful_moves.append(experience)

                    elif outcome == "failure":
                        prior_failed_moves.append(experience)

                lesson = experience.get("lesson", "")
                if lesson:
                    lessons.append(lesson)

            # Extract current-run movement history
            successful_current_moves = []
            failed_directions = []

            for experience in current_run_memory:

                action_info = experience.get("action", {})

                if action_info.get("action") == "MOVE_TO_ADJACENT_LOCATION":

                    if experience.get("outcome") == "success":
                        successful_current_moves.append(
                            (
                                experience.get("location_id"),
                                action_info.get("direction")
                            )
                        )

                    elif experience.get("reason") == "door_locked":
                        failed_directions.append(
                            action_info.get("direction")
                        )

            # Identify kitchen directions when restricted
            if "do not enter kitchen" in mission.get("constraints", []):

                glimpses = current_observation.get("glimpses", {})

                for direction, objects in glimpses.items():
                    if all(item in objects for item in ["counter", "fridge", "stove"]):
                        failed_directions.append(direction)

                for obj in detections:
                    if obj.get("label") == "sign":

                        sign_text = obj.get("attributes", {}).get("text", "")

                        if "kitchen" in sign_text.lower() and "(" in sign_text and ")" in sign_text:
                            direction = sign_text.split("(")[-1].split(")")[0].strip()
                            failed_directions.append(direction)

            # Remove exits that are currently blocked or already traversed
            available_exits = [
                direction for direction in exits
                if direction not in failed_directions
                and (current_location, direction) not in successful_current_moves
            ]

            # Identify exits that may lead to dead ends
            low_priority_exits = []

            for direction, objects in current_observation.get("glimpses", {}).items():

                if "box" in objects and "storage" in dead_end_types:
                    low_priority_exits.append(direction)

                if "vacuum" in objects and "closet" in dead_end_types:
                    low_priority_exits.append(direction)

            # Identify promising exits
            high_priority_exits = []

            for direction, objects in current_observation.get("glimpses", {}).items():

                if "dining_table" in objects:
                    high_priority_exits.append(direction)



            available_exits.sort(
                key=lambda direction: (
                    direction in low_priority_exits,
                    direction not in high_priority_exits
                )
            )

            # Find the most recent matching prior movement
            preferred_direction = None
            latest_date = ""

            for direction in available_exits:

                for experience in prior_successful_moves + prior_failed_moves:

                    situation = experience.get("situation", {})
                    action_info = experience.get("action", {})

                    if (
                        situation.get("location_type") == current_type
                        and action_info.get("direction") == direction
                    ):

                        date = experience.get("last_seen", "")

                        if date > latest_date:
                            latest_date = date

                            if experience.get("outcome") == "success":
                                preferred_direction = direction
                            else:
                                preferred_direction = None

            # Choose direction
            if preferred_direction:
                direction = preferred_direction

            elif available_exits:
                direction = available_exits[0]

            else:
                direction = None

            if direction:
                action = {
                    "action": "MOVE_TO_ADJACENT_LOCATION",
                    "direction": direction
                }

                reason = "Exploring an available exit, using prior experience where relevant."
                confidence = 0.75

            else:
                action = {
                    "action": "STOP_AND_REPORT",
                    "report": "No unexplored available exits remain."
                }

                reason = "All available exits are blocked or already explored."
                confidence = 0.9

    return {
        "action": action,
        "reason": reason,
        "confidence": confidence,
        "unknowns": unknowns,
        "source": "rules"
    }



def check_format(action, observation):
    """Plumbing check: is this a real action with valid arguments? Returns a list of problems (empty = ok).
    Constraint and safety checks (kitchen, repeated failures, budget) are yours to add in check_rules()."""
    problems = []
    if not isinstance(action, dict) or action.get("action") not in ACTIONS:
        return [f"unknown action: {action!r}"]
    for arg in ACTIONS[action["action"]]:
        if arg not in action:
            problems.append(f"missing argument '{arg}'")
    if action["action"] == "MOVE_TO_ADJACENT_LOCATION":
        exits = [e if isinstance(e, str) else e["direction"] for e in observation.get("exits", [])]
        if action.get("direction") not in exits:
            problems.append(f"no doorway to the {action.get('direction')}")
    if action["action"] in ("INSPECT", "TAKE_PICTURE"):
        ids = {d["det_id"] for d in observation.get("detections", [])}
        if action.get("target") not in ids:
            problems.append(f"target {action.get('target')} is not in the current detections")
    return problems


def check_rules(action, observation, mission, current_run_memory):
    """Your safety layer. Return a list of problems. Ideas: kitchen cues, repeated failures, low budget."""
    raise NotImplementedError("check_rules")


def parse_json(text):
    """Pull the first JSON object out of a model reply. Returns None if there isn't one."""
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        return None
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError:
        return None
