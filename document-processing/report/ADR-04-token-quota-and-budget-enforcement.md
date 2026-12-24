# ADR-04: Token Quota and Budget Enforcement

- **Status:** Proposed
- **Decision Category:** Cost Management
- **Date:** December 2026

## 1. Context

The AI Document Intelligence platform provides LLM-powered document processing and question answering.

As the number of users grows, uncontrolled token consumption can cause unpredictable operating costs.

A small number of users or tenants may generate a large volume of requests and consume a disproportionate share of the monthly LLM budget.

Therefore, the platform requires a centralized mechanism to monitor and enforce token quotas and budget limits.

## 2. Decision

The platform will implement centralized token quota and budget enforcement within the LLM Request Management Service.

The policy will include:

- Maximum input tokens per request.
- Maximum output tokens per request.
- Daily token quotas per user.
- Monthly token quotas per user.
- Usage limits per tenant.
- Global monthly LLM spending limits.

Before submitting an LLM request, the system checks the user's and tenant's remaining quota.

After the request completes, actual token usage and estimated cost are recorded.

The platform will use Redis for fast quota checks and PostgreSQL for persistent usage records and billing reports.

When a quota is exceeded, the request will be rejected with a clear usage-limit message unless an administrator has approved additional capacity.

## 3. Alternatives Considered

### Alternative A: No Usage Limits

Allow users to submit unlimited LLM requests.

**Advantages:**
- Simple implementation.
- No restrictions on user activity.

**Disadvantages:**
- Unpredictable operating costs.
- Increased risk of abuse.
- Difficult budget forecasting.

### Alternative B: Manual Usage Monitoring

Administrators periodically review token consumption and intervene when necessary.

**Advantages:**
- Low initial implementation complexity.

**Disadvantages:**
- Slow response to excessive usage.
- Limited protection against sudden cost increases.

### Alternative C: Centralized Automated Quota Enforcement (Selected)

The system automatically checks and enforces quotas before LLM requests are processed.

**Advantages:**
- Predictable cost management.
- Better tenant isolation.
- Immediate enforcement.
- Supports growth from K10 to M1.

**Disadvantages:**
- Additional implementation complexity.
- Requires synchronization between quota checks and usage records.

## 4. Consequences

### Positive Consequences

- Prevents uncontrolled token consumption.
- Supports monthly budget planning.
- Improves fairness between users and tenants.
- Provides administrators with detailed usage reports.

### Negative Consequences

- Requires quota configuration and maintenance.
- Users may experience request rejection after reaching limits.
- Distributed quota enforcement requires careful consistency management.

## 5. Implementation Considerations

Redis will maintain frequently accessed quota counters to support fast request validation.

PostgreSQL will store persistent usage records, including user ID, tenant ID, model identifier, input tokens, output tokens, and estimated request cost.

Quota policies will be configurable by administrators.

The system will generate alerts when global spending approaches predefined budget thresholds.

Quota enforcement must remain effective across multiple backend instances and distributed services.
