# Arquitecture

## Overview
This system is a lightweight batch orchestration platform designed to define, schedule and execute non-interactive operational tasks in a controlled and observable manner. It provides a centralized execution model for batch workloads while remaining independent from specific execution environments or cloud providers.

## Core Components

* **Orchestrator:** Coordinates task execution, dependencies and scheduling.
* **Workers:** Execute individual batch tasks in isolation.
* **Config:** Declarative definitions of tasks, execution rules and pipelines.
* **Runtime:** Manages execution state, events and metadata.
* **Observability:** Provides logs, metrics and traces for monitoring and debugging.

## Execution Flow

1. Batch task and execution rules are defined through declarative configuration.
2. The Orquestrator load and validate the configuration.
3. Based on scheduling or triggering events, the Orquestrator determines which tasks are elegible for execution.
4. Tasks are dispatched to Workers according to their dependencies and execution order.
5. Workers execute tasks in isolation and report execution results.
6. The Runtime component records execution states, events and outcomes.
7. Observability components collect logs and metrics during the entire execution lifecycle.
8. In case of failure, retry or error-handling policies are applied.

## Non-goals

* Real-time processing
* Heavy or large-scale workloads
* User-facing interfaces
* Strong consistency guarantees
* End user management

## Component interactions
The Orchestrator coordinates the execution of all batch tasks. It reads the declarative configuration and determines which tasks should run, in which order, and with which dependencies. Tasks are dispatched to Workers, which execute them in isolation and report execution results back to the Runtime. The Runtime records task states and outcomes. Observability components collect logs and metrics throughout the execution lifecycle, providing visibility into the system’s operation. External triggers, such as CI pipelines or scheduled events, initiate the workflow.

![alt text](Images/dotdiagram.png)

## Failure model / error handling
- **Types of failures**: worker crashes, configuration errors, communication failures, runtime persistence errors
- **Recovery strategies**: retries, fail-safe execution, logging, metrics, alerting
- **Guarantees**: execution correctness, traceability
- **Non-goals**: true high availability, full tolerance to infrastructure failures

**Workflow summary**: When a task fails, the Orchestrator applies retry policies. If retries are exhausted, the failure is recorded and dependent tasks are skipped. Observability components provide logging and metrics throughout the lifecycle.

## Configuration lifecycle

1. **Definition**: Batch tasks, dependencies, triggers, and retry policies are defined in declarative configuration files.
2. **Validation**: The system checks syntax, dependency consistency, and correctness before execution.
3. **Application**: The Orchestrator loads validated configuration, determines task execution order, and dispatches tasks to Workers.
4. **Runtime updates**: Execution results and states are recorded by the Runtime component; Observability captures logs and metrics.
5. **Change management**: Configuration updates are applied in subsequent executions; previous versions can be restored if necessary.

**Limitations**: Configuration is static during execution and does not support dynamic updates in-flight.

## Observability details

1. **Logs**: Record the start, end, errors, and retries of each batch task.
2. **Metrics**: Collect key metrics such as total number of tasks executed, percentage of tasks completed successfully, percentage of failed or skipped tasks, and mean execution time.
3. **Tracing / execution lifecycle**: Capture the execution flow of tasks, including dependencies, start/end times, and status transitions to facilitate debugging and analysis.
4. **Alerts / notifications**: Notify of critical errors, such as failures of essential tasks or large-scale failures affecting multiple tasks.

# Batch Orchestration System Architecture

- **Triggers / CI** → lightblue  
- **Core components** → lightgreen  
- **Failures / error handling** → lightcoral  
- **Configuration lifecycle** → lightorange  
- **Observability** → lightyellow

![System architecture showing core components, failure handling, configuration lifecycle, and observability](Images/diagrama.jpg)
