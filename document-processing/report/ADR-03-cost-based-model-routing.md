# ADR-03: Cost-Based Model Routing

- **Status:** Proposed
- **Decision Category:** Cost Management
- **Date:** December 2026

## 1. Context

The AI Document Intelligence platform uses external Large Language Models through OpenRouter to support document summarization, question answering, and information extraction.

Different models have different pricing, capabilities, response times, and availability levels.

Using expensive models for every request can significantly increase operating costs, especially as the platform grows from K10 to M1.

Therefore, the platform requires a model routing strategy that balances cost, quality, and performance.

## 2. Decision

The platform will implement a centralized cost-based model routing policy inside the LLM Request Management Service.

The routing policy will classify requests into three complexity levels:

1. **Low Complexity:** Simple questions, short summaries, and basic information extraction will use low-cost models.
2. **Medium Complexity:** Standard document question answering and general analysis will use balanced models.
3. **High Complexity:** Complex reasoning and difficult document analysis will use high-capability models.

The routing decision will consider:

- Estimated request complexity.
- Model capabilities and context window.
- Input and output token costs.
- Provider availability and response latency.
- Privacy and Zero Data Retention requirements.

The selected model must also satisfy the configured maximum price and approved provider policies.

## 3. Alternatives Considered

### Alternative A: Use One Fixed Model

All requests would be sent to a single model.

**Advantages:**
- Simple implementation.
- Predictable model behavior.

**Disadvantages:**
- Higher costs for simple requests.
- Limited flexibility when model availability changes.

### Alternative B: Random Model Selection

The system would select a model without considering task complexity.

**Advantages:**
- Simple selection logic.

**Disadvantages:**
- Unpredictable response quality.
- No reliable cost optimization.

### Alternative C: Cost-Based Model Routing (Selected)

The system selects models according to task complexity, pricing, capabilities, and availability.

**Advantages:**
- Better cost control.
- Improved flexibility.
- More appropriate model selection.

**Disadvantages:**
- Additional routing complexity.
- Requires continuous model pricing and capability updates.

## 4. Consequences

### Positive Consequences

- Reduces unnecessary LLM expenses.
- Improves cost efficiency as user traffic grows.
- Supports multiple model providers through OpenRouter.
- Allows administrators to update routing policies centrally.

### Negative Consequences

- Requires model evaluation and routing maintenance.
- Different models may produce different response formats or quality.
- Incorrect complexity classification may affect response quality.

## 5. Implementation Considerations

The Model Registry will store model identifiers, pricing information, capabilities, and provider constraints.

The LLM Request Management Service will apply routing policies before submitting requests to OpenRouter.

Routing decisions and estimated costs will be logged for monitoring and future optimization.

New models must pass compatibility and quality evaluation before being added to production routing policies.
