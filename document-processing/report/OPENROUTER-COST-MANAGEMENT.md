# OpenRouter Cost Management Strategy

## 1. Introduction

The AI Document Intelligence platform uses OpenRouter to access external Large Language Models (LLMs). Since LLM requests generate usage-based costs, the system requires a centralized cost management strategy.

The main objective is to control monthly AI expenses while maintaining acceptable response quality, availability, and user experience.

## 2. Provider and Model Price Policies

The LLM Request Management Service applies pricing policies before sending requests to OpenRouter.

The following policies are used:

- **Maximum Price (`max_price`):** Defines the maximum acceptable price for model requests.
- **Provider Allowlist:** Specifies providers that are approved for use.
- **Provider Denylist:** Blocks providers that do not satisfy cost, privacy, or reliability requirements.
- **Price Floor:** Establishes a minimum pricing threshold when required by the routing policy.

These policies prevent unexpected provider selection and help keep LLM expenses within the defined budget.

## 3. Multi-Level Model Routing

The platform uses a multi-level routing strategy to select an appropriate model.

1. **Level 1 – Low-Cost Models:** Simple tasks, short summaries, and basic questions are routed to low-cost models.
2. **Level 2 – Balanced Models:** Normal document question-answering requests use models that provide a balance between cost and quality.
3. **Level 3 – High-Capability Models:** Complex reasoning and difficult document analysis requests may use more capable models.

The routing decision considers task complexity, model capabilities, response quality, availability, and estimated token cost.

## 4. Caching Strategy

Caching reduces repeated LLM requests and improves response time.

The platform uses three caching approaches:

- **Exact Cache:** Stores responses for identical requests.
- **Semantic Cache:** Reuses previous answers when a new question is sufficiently similar to an earlier question and the document context is unchanged.
- **Prompt Cache:** Uses provider-supported prompt caching when available to reduce repeated input processing costs.

Cache entries must respect tenant isolation, document permissions, and document version changes.

## 5. Per-User Token Quotas

To prevent excessive usage, the platform defines token quotas for each user.

The quota management policy includes:

- Maximum input tokens per request.
- Maximum output tokens per request.
- Daily token usage limits.
- Monthly token usage limits.
- Usage tracking per user and tenant.

When a user reaches the configured quota, the system can reject additional requests or require an administrator to approve additional usage.

## 6. Budget Monitoring and Alerts

The LLM Request Management Service records token usage, selected models, provider information, and estimated request costs.

Administrators can monitor:

- Daily and monthly LLM expenses.
- Cost per user and tenant.
- Cost per model and provider.
- Cache hit rate.
- Requests rejected by pricing or quota policies.

The system generates alerts when usage approaches predefined budget thresholds.

## 7. Conclusion

The proposed cost management strategy combines provider restrictions, price limits, multi-level model routing, caching, and user quotas.

These mechanisms help the platform control LLM expenses as it grows from K10 to M1 while maintaining service quality and predictable operating costs.
