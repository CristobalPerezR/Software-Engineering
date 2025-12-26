# Decisions

## Why not a user interface?

The system is designed to operate automatically and asynchronously, orchestrating batch tasks through worker components. None of the system layers are intended to be directly interacted with by end users during execution.

Introducing a user interface would not provide additional functional value and would increase system complexity, resource consumption and maintenance overhead. Observability and operational insight are instead achieved through logs, metrics and declarative configuration.

## Why declarative configuration?

Declarative configuration allows batch workflows to be defined by describing the desired execution state rather than the execution logic itself. This approach enables clear separation between what needs to be executed and how the system performs the execution.

By using declarative definitions, batch processes become easier to reason about, version, validate and integrate into automated pipelines. This also reduces coupling between configuration and runtime logic, improving maintainability and operational predictability.

## Why batch processing instead of streaming?

Batch processing is well suited for workloads that prioritize data completeness, consistency and controlled execution over low-latency processing. Many batch jobs are naturally scheduled during off-peak hours, which helps reduce infrastructure costs and operational pressure during high-demand periods.

Streaming systems are designed for continuous, real-time processing and typically require persistent resource allocation. While they scale well for sustained data flows, they introduce additional complexity related to ordering, consistency and fault handling. For use cases such as end-of-day reporting or scheduled operational tasks, batch execution provides a simpler, more cost-efficient and operationally predictable scaling model.

## Why not true high availability?

The system is designed to execute batch workloads within controlled execution windows, typically during off-peak hours. In this context, temporary unavailability does not necessarily represent a critical failure, as tasks can be retried or rescheduled without impacting end users directly.

Implementing true high availability would significantly increase system complexity and resource requirements, while providing limited operational benefit for end-of-day reporting or scheduled batch jobs. The system instead prioritizes recoverability, retry mechanisms and execution correctness over continuous availability.