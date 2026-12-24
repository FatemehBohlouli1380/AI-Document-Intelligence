```mermaid
flowchart TB
    USER["React Frontend"]

    subgraph BACKEND["FastAPI Backend - K10 Modular Monolith"]
        API["API Controller Layer"]

        subgraph COMPONENTS["Backend Components"]
            AUTH["Authentication and RBAC Component"]
            DOC["Document Management Component"]
            PROC["Document Processing Orchestrator"]
            RET["Retrieval Service"]
            RAG["RAG Orchestration Component"]
            CIT["Citation and Source Mapping"]
            LLM["LLM Request Management"]
            CACHE["Cache Management"]
        end
    end

    PG[("PostgreSQL")]
    S3[("S3 / MinIO Object Storage")]
    MQ[["RabbitMQ"]]
    WORKER["Document Processing Workers"]
    QDRANT[("Qdrant Vector Database")]
    REDIS[("Redis Cache")]
    OR["OpenRouter API"]
    MODEL["External Language Models"]

    USER --> API

    API --> AUTH
    API --> DOC
    API --> RAG

    DOC --> PG
    DOC --> S3
    DOC --> PROC

    PROC --> MQ
    MQ --> WORKER
    WORKER --> S3
    WORKER --> QDRANT
    WORKER --> PG

    RAG --> RET
    RET --> QDRANT
    RET --> CACHE
    CACHE --> REDIS

    RAG --> CIT
    RAG --> LLM
    LLM --> OR
    OR --> MODEL

    CIT --> API
    LLM --> API
    ```
