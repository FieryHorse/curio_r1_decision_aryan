
flowchart TD
    A["Mission Instruction"] --> B["Mission Parser"]
    C["Current Observation"] --> D["Decision Engine"]
    E["Prior Experiences"] --> D
    F["Current-Run Memory"] --> D
    B --> D
    D --> G{"Evaluate Evidence"}
    G --> H["Verify Cup-Saucer Relationship"]
    G --> I["Check Constraints"]
    G --> J["Prioritise Exploration"]
    H --> K["Select Action"]
    I --> K
    J --> K
    K --> L["EXPLORE / MOVE / INSPECT"]
    K --> M["TAKE_PICTURE / STOP_AND_REPORT"]
    L --> N["Environment Feedback"]
    M --> N
    N --> F
