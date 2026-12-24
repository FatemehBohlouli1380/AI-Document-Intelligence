# ADR-01: Model Registry and Model Selection

## Status
Proposed

## Context

The AI Document Intelligence system uses Large Language Models (LLMs) to generate answers based on retrieved document content.

Different language models may have different capabilities, costs, response times, and availability.

Therefore, the system needs a centralized mechanism to maintain model information and select an appropriate model for each request.

## Decision

We decided to use a centralized Model Registry to maintain information about available language models.

The Model Registry will store the following information:

- Model name and identifier
- Provider information
- Model version
- Supported capabilities
- Context window size
- Cost information
- Availability status

A Model Selection component will use this information to select an appropriate model based on system requirements and selection policies.

The LLM Request Service will communicate with the selected provider through OpenRouter.

## Alternatives Considered

### 1. Hardcoded Model Selection

Model names and configurations could be defined directly inside the application.

However, this approach makes model updates and configuration management more difficult.

### 2. Centralized Model Registry

A centralized registry maintains model information in one place and allows the system to manage model configurations more easily.

This option was selected because it provides better flexibility and maintainability.

## Consequences

### Positive Consequences

- Centralized management of model information.
- Easier addition and removal of models.
- More flexible model selection.
- Easier comparison of model capabilities and costs.
- Reduced dependency on a single language model.

### Negative Consequences

- Additional architectural complexity.
- The Model Registry requires regular updates.
- Model selection policies need to be maintained.

## Conclusion

The centralized Model Registry and Model Selection approach provides a flexible and maintainable solution for managing language models in the AI Document Intelligence system.
