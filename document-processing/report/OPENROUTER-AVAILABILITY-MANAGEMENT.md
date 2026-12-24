# OpenRouter Availability Management Strategy

## 1. Introduction

The AI Document Intelligence platform depends on OpenRouter to access external Large Language Models. Provider failures, rate limits, network errors, and insufficient credits can affect response availability.

This strategy defines mechanisms to maintain service reliability and provide controlled recovery from failures.

## 2. Two-Layer Failover Strategy

The platform uses two layers of failover.

### Layer 1: OpenRouter Model Fallback

OpenRouter supports model fallback through the `models` array in supported request configurations.

The platform can specify multiple eligible models in priority order. If a selected model is unavailable or returns an eligible error, OpenRouter can attempt another model.

The configured fallback models must satisfy the platform's cost, capability, and privacy requirements.

### Layer 2: Application-Level Failover

The LLM Request Management Service implements additional reliability mechanisms:

- **Circuit Breaker:** Temporarily stops requests to providers that repeatedly fail.
- **Exponential Backoff:** Increases the delay between retry attempts.
- **Fallback Selection:** Selects another approved model or provider when the primary option is unavailable.
- **Timeout Management:** Prevents requests from waiting indefinitely.

The application-level layer provides control beyond OpenRouter's model fallback mechanism.

## 3. Handling HTTP Errors

The system handles common OpenRouter errors through different recovery policies.

### HTTP 429 – Rate Limit

A 429 response indicates that a request has exceeded a rate limit.

The system:

1. Checks the `Retry-After` header when available.
2. Applies exponential backoff with randomized delay.
3. Limits the number of retry attempts.
4. Uses an eligible alternative model when appropriate.
5. Applies backpressure if the service continues receiving excessive requests.

### HTTP 402 – Payment Required

A 402 response can indicate insufficient credits or a payment-related restriction.

The system:

1. Stops repeated retries that cannot resolve the payment problem.
2. Records the error and notifies administrators.
3. Checks whether an approved alternative funding configuration is available.
4. Uses an eligible alternative route only if its billing and privacy policies permit it.

HTTP 402 must not be treated as an ordinary transient provider failure.

## 4. Backpressure and Request Control

During traffic spikes or provider degradation, the platform applies backpressure to protect its services.

The mechanisms include:

- Request rate limiting at the API Gateway.
- Bounded queues for asynchronous processing.
- Queue depth monitoring.
- Admission control for expensive LLM requests.
- Controlled worker concurrency.
- Temporary rejection or delayed processing of non-critical requests.

These mechanisms prevent overload from spreading across the platform.

## 5. Circuit Breaker and Recovery

The Circuit Breaker monitors provider failures.

It uses three states:

- **Closed:** Requests are allowed normally.
- **Open:** Requests to the failing provider are temporarily blocked.
- **Half-Open:** A limited number of test requests are allowed to determine whether the provider has recovered.

After successful test requests, the Circuit Breaker returns to the Closed state.

## 6. OpenRouter Credits and BYOK Strategy

The platform initially uses OpenRouter credits to simplify model access and centralized provider management.

As usage grows, the platform evaluates whether Bring Your Own Key (BYOK) is more appropriate.

The migration decision considers:

- Monthly LLM spending.
- BYOK provider pricing and discounts.
- Expected request volume.
- Operational complexity of managing provider credentials.
- Reliability and privacy requirements.

A migration threshold must be defined through quantitative cost analysis rather than an arbitrary user count.

BYOK is introduced only when its expected financial and operational benefits justify the additional complexity.

## 7. Monitoring and Alerts

The platform monitors:

- Provider availability and error rates.
- HTTP 429 and HTTP 402 frequency.
- Retry and fallback rates.
- Circuit Breaker state changes.
- Request latency.
- Queue depth and processing delays.
- OpenRouter credit balance and usage.

Administrators receive alerts when reliability or budget thresholds are exceeded.

## 8. Conclusion

The availability strategy combines OpenRouter model fallback, application-level Circuit Breaker, exponential backoff, error-specific handling, and backpressure.

These mechanisms help maintain reliable LLM access while the platform evolves from K10 to M1.
