# ADR-05: Provider Failover and Circuit Breaker

- **Status:** Proposed
- **Decision Category:** Availability Management
- **Date:** December 2026

## 1. Context

The AI Document Intelligence platform depends on OpenRouter to access external Large Language Models.

Model providers may experience temporary outages, network failures, timeouts, or rate limits. These failures can interrupt user requests and negatively affect service availability.

Repeatedly sending requests to an unavailable provider can also increase latency, waste resources, and overload the system.

Therefore, the platform requires a reliable failover and failure-isolation strategy.

## 2. Decision

The platform will implement a two-layer failover strategy.

### Layer 1: OpenRouter Model Fallback

The LLM Request Management Service may submit multiple eligible model options through OpenRouter's supported `models` fallback configuration.

OpenRouter can attempt alternative models when an eligible failure occurs.

All fallback models must satisfy the platform's pricing, capability, and privacy policies.

### Layer 2: Application-Level Circuit Breaker

The application will implement a Circuit Breaker in the LLM Request Management Service.

The Circuit Breaker will use three states:

- **Closed:** Requests are sent to the selected provider normally.
- **Open:** Requests to the failing provider are temporarily blocked.
- **Half-Open:** A limited number of test requests are allowed to check recovery.

If the primary provider continues to fail, the application selects an approved fallback model or provider.

Retry attempts will use exponential backoff and randomized delays.

HTTP 429 responses will respect the `Retry-After` header when available. HTTP 402 responses will trigger billing-related handling rather than repeated transient retries.

## 3. Alternatives Considered

### Alternative A: Retry Without Circuit Breaker

The application would retry failed requests without monitoring provider health.

**Advantages:**
- Simple implementation.
- Minimal state management.

**Disadvantages:**
- Repeated requests to unavailable providers.
- Increased latency and resource consumption.
- Risk of cascading failures.

### Alternative B: Application-Level Circuit Breaker Only

The application would manage all provider failures without using OpenRouter model fallback.

**Advantages:**
- Centralized application control.
- Customizable failure policies.

**Disadvantages:**
- More application-side routing complexity.
- Less use of OpenRouter's built-in fallback capabilities.

### Alternative C: Two-Layer Failover (Selected)

The system combines OpenRouter model fallback with application-level Circuit Breaker and retry policies.

**Advantages:**
- Multiple recovery mechanisms.
- Better isolation of provider failures.
- Improved reliability and operational control.

**Disadvantages:**
- More complex failure handling.
- Requires careful coordination to avoid duplicate retries.

## 4. Consequences

### Positive Consequences

- Reduces the impact of provider outages.
- Prevents repeated requests to unhealthy providers.
- Improves request recovery and service reliability.
- Supports multiple approved models and providers.

### Negative Consequences

- Requires monitoring provider health.
- Adds operational complexity.
- Fallback models may have different costs, latency, or response quality.

## 5. Implementation Considerations

The LLM Request Management Service will track provider failures, timeouts, and recovery status.

Circuit Breaker thresholds, retry limits, and backoff intervals will be configurable.

The system will monitor fallback frequency, provider error rates, and request latency.

Fallback requests must preserve tenant privacy requirements, model compatibility, and configured price limits.

The implementation must prevent uncontrolled retry loops between OpenRouter and the application layer.
