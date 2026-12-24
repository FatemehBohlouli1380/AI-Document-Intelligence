
# 02 - RAG and Model Management Architecture

## Component Diagram 2: Retrieval-Augmented Generation and Model Management

This diagram illustrates document retrieval, model selection, answer generation, source citation, and privacy control.

```mermaid
flowchart TB
    U["User"]
    FE["React Frontend"]

    subgraph BACKEND["FastAPI Backend"]
        AUTH["Authentication and RBAC"]
        RAG["RAG Orchestration"]
        RET["Retrieval Service"]
        CIT["Citation and Source Mapping"]
        LLM["LLM Request Service"]
    end

    DB[("PostgreSQL<br/>Document Metadata")]
    Q[("Qdrant<br/>Document Vectors and Chunk Metadata")]
    REDIS[("Redis<br/>Cache")]

    subgraph MODEL["Model Management"]
        REG["Model Registry"]
        SELECT["Model Selection and Provider Selection"]
        COMP["Model Version and Compatibility Management"]
    end

    subgraph PRIVACY["Privacy Controls"]
        ZDR["ZDR Policy Filtering"]
    end

    OR["OpenRouter"]
    AI["Selected Language Model"]

    U --> FE
    FE --> AUTH
    AUTH --> RAG

    RAG --> RET
    RET --> Q
    RET --> DB
    RET --> REDIS

    Q --> RET
    DB --> RET
    RET --> RAG

    RAG --> LLM
    LLM --> REG
    REG --> SELECT
    REG --> COMP
    SELECT --> LLM
    COMP --> LLM

    LLM --> ZDR
    ZDR --> OR
    OR --> AI
    AI --> OR
    OR --> ZDR
    ZDR --> LLM

    LLM --> RAG
    RAG --> CIT
    RET --> CIT
    DB --> CIT
    CIT --> FE
    FE --> U
```

## Main Components

- **React Frontend:** Provides the user interface for submitting questions and viewing answers.
- **Authentication and RBAC:** Controls user identity and access permissions.
- **RAG Orchestration:** Coordinates retrieval and answer generation.
- **Retrieval Service:** Finds relevant document chunks using Qdrant and document metadata.
- **Citation and Source Mapping:** Connects generated answers to document pages and sections.
- **Model Registry:** Maintains information about available models and their configurations.
- **Model Selection:** Selects an appropriate model and provider according to system policies.
- **Model Compatibility Management:** Tracks model versions and compatibility requirements.
- **LLM Request Service:** Manages requests sent to language models.
- **ZDR Policy Filtering:** Applies Zero Data Retention privacy requirements before external model requests.
- **OpenRouter:** Provides access to selected language models.
- **Redis:** Supports caching where appropriate.
