```mermaid
stateDiagram-v2
    [*] --> Dirty: Patient discharged
    Dirty --> InProgress: EVS tech starts cleaning
    InProgress --> Clean: Tech marks done
    Clean --> Inspected: Supervisor checks
    Clean --> Dirty: Fails inspection
    Inspected --> [*]: Ready for next patient
```
