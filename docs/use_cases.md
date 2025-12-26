# Use cases

## Nightly data consolidation

* **Primary component**: Orchestrator
* **Description**: Automatically perform nightly consolidation of data from multiple sources to generate a unified dataset ready for reporting and analysis.
* **Main flow**:
    1. The Orchestrator initializes the nightly process according to a predefined schedule.
    2. The Orchestrator loads and validates the batch configuration.
    3. Based on task definitions and execution dependencies, the Orchestrator determines the set of tasks to be executed.
    4. Tasks are dispatched to Workers according to their execution order and dependency graph.
    5. Workers execute tasks in isolation and report execution results.
    6. Execution states and outcomes are recorded by the Runtime component.
    7. In case of failure, retry and error-handling policies are applied. Otherwise, the process is marked as finished successfully

## Scheduled data synchronization
* **Primary component**: Orchestrator
* **Description**: Automatically performs data synchronization according to a predefined schedule. Useful for keeping different databases consistent, such as primary and analysis databases.
* **Main flow**:
    1. Batch tasks and execution rules are defined through declarative configuration.
    2. The Orchestrator loads and validates the configuration.
    3. Based on task definitions and execution dependencies, the Orchestrator determines the set of tasks to be executed.
    4. Tasks are dispatched to Workers according to their execution order and dependency graph.
    5. Workers execute tasks in isolation and report execution results.
    6. Execution states and outcomes are recorded by the Runtime component.
    7. Observability components collect logs and metrics during the entire execution lifecycle.
    8. In case of failure, retry or error-handling policies are applied. Otherwise, the process is marked as finished successfully.


## CI-driven batch execution
* **Primary component**: Orchestrator
* **Description**: Automatically executes batch tasks triggered by changes in a CI pipeline, enabling automated data processing, validation, and integration without manual intervention.
* **Main flow**: 
    1. Batch tasks and execution rules are defined through declarative configuration.
    2. A CI pipeline detects a code or data change and triggers the Orchestrator.
    3. The Orchestrator loads and validates the configuration.
    4. Based on task definitions and execution dependencies, the Orchestrator determines the set of tasks to be executed.
    5. Tasks are dispatched to Workers according to their execution order and dependency graph.
    6. Workers execute tasks in isolation and report execution results.
    7. Execution states and outcomes are recorded by the Runtime component.
    8. Observability components collect logs and metrics during the entire execution lifecycle.
    9. In case of failure, retry or error-handling policies are applied. Otherwise, the process is marked as finished successfully.