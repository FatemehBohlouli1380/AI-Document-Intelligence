# ADR-06: Backpressure and Traffic Management

- **Status:** Proposed
- **Decision Category:** Availability Management
- **Date:** December 2026

## 1. Context

The AI Document Intelligence platform handles interactive user requests and asynchronous document-processing jobs.

As the platform grows from K10 to M1, sudden traffic spikes may overload API services, databases, message queues, and document-processing workers.

Without traffic control, excessive requests can cause increased latency, resource exhaustion, queue congestion, and cascading service failures.

Therefore, the platform requires a traffic management strategy that protects system stability under high load.

## 2. Decision

The platform will implement centralized traffic management and backpressure mechanisms.

The strategy includes:

### API Gateway Rate Limiting

The API Gateway will enforce configurable request limits based on:

- User identity.
- Tenant identity.
- Request type.
- Available service capacity.

### Bounded Message Queues

RabbitMQ queues will use configurable capacity and monitoring policies.

When queue depth approaches predefined limits, the system will reduce incoming background workload or delay job acceptance.

### Worker Concurrency Control

Document-processing workers will scale according to queue depth, processing latency, and available infrastructure resources.

Worker concurrency will be limited to protect databases, object storage, and embedding services.

### Admission Control

The platform will evaluate system capacity before accepting expensive or non-critical operations.

During overload, the system may temporarily reject requests or return a retry-later response.

### Priority-Based Processing

Interactive user requests will receive priority over non-urgent background processing where resource contention occurs.

Background document-processing jobs may be delayed without blocking interactive services.

## 3. Alternatives Considered

### Alternative A: Unlimited Request Acceptance

The platform would accept all incoming requests without traffic limits.

**Advantages:**
- Simple implementation.
- No immediate request rejection.

**Disadvantages:**
- High risk of resource exhaustion.
- Uncontrolled queue growth.
- Increased latency and potential service outages.

### Alternative B: Fixed Global Rate Limiting

The platform would enforce one fixed request limit for all users and services.

**Advantages:**
- Easy to configure.
- Predictable request volume.

**Disadvantages:**
- Does not account for different tenant usage patterns.
- Cannot adapt effectively to changing infrastructure capacity.
- May unnecessarily restrict low-cost operations.

### Alternative C: Adaptive Backpressure and Admission Control (Selected)

The platform combines rate limiting, bounded queues, worker concurrency control, and capacity-aware admission decisions.

**Advantages:**
- Protects critical services.
- Supports gradual scaling.
- Improves system stability during traffic spikes.
- Separates interactive and background workloads.

**Disadvantages:**
- Requires monitoring and configuration.
- May temporarily delay or reject non-critical requests.
- Adds operational complexity.

## 4. Consequences

### Positive Consequences

- Reduces the risk of cascading failures.
- Prevents uncontrolled queue growth.
- Protects database and worker capacity.
- Improves reliability during sudden traffic spikes.
- Supports horizontal scaling from K10 to M1.

### Negative Consequences

- Some requests may be delayed or rejected during overload.
- Requires capacity monitoring and alerting.
- Adaptive policies require continuous tuning.

## 5. Implementation Considerations

The API Gateway will apply rate limits and admission control.

RabbitMQ queue depth and processing latency will be monitored continuously.

Worker pools will support controlled horizontal scaling.

The platform will expose metrics for rejected requests, queue waiting time, worker utilization, and service latency.

Thresholds for rate limiting, queue capacity, and worker concurrency will be established through load testing and updated as the platform grows.
