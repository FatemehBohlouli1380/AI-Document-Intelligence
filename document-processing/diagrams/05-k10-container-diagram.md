```mermaid
flowchart TB
    USER["User"]
    ADMIN["System Administrator"]

    subgraph SYSTEM["AI Document Intelligence System - K10"]
        FE["React Frontend"]
        LB["Load Balancer"]
        BE["FastAPI Backend - Modular Monolith"]

        subgraph MODULES["Backend Modules"]
            AUTH["Authentication and RBAC"]
            DOC["Document Management"]
            PROC["Processing Management"]
            RAG["RAG Orchestration"]
            LLM["LLM Request Management"]
        end

        PG[("PostgreSQL")]
        REDIS[("Redis Cache")]
        S3[("S3 / MinIO Object Storage")]
        MQ[["RabbitMQ"]]
        WORKER["Document Processing Workers"]
        QDRANT[("Qdrant Vector Database")]
    end

    OPENROUTER["OpenRouter API"]
    MODELS["External Language Models"]

    USER --> FE
    ADMIN --> FE
    FE --> LB
    LB --> BE
    BE --> MODULES

    AUTH --> PG
    DOC --> PG
    DOC --> S3
    DOC --> MQ
    PROC --> MQ
    MQ --> WORKER
    WORKER --> S3
    WORKER --> QDRANT
    RAG --> QDRANT
    RAG --> REDIS
    RAG --> LLM
    LLM --> OPENROUTER
    OPENROUTER --> MODELS
```
