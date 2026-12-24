```mermaid
flowchart TB
    USER["Users"]
    ADMIN["System Administrators"]

    subgraph PLATFORM["AI Document Intelligence Platform - M1"]
        GATEWAY["API Gateway"]

        AUTH["Authentication and User Service"]
        DOC["Document Service"]
        PROC["Processing Orchestrator"]
        RET["Retrieval and RAG Service"]
        LLM["LLM Request Management Service"]

        MQ[["RabbitMQ Cluster"]]
        WORKERS["Scalable Document Processing Workers"]
    end

    PG[("PostgreSQL Cluster")]
    S3[("S3 / MinIO Object Storage")]
    QDRANT[("Qdrant Cluster")]
    REDIS[("Redis Cluster")]

    OPENROUTER["OpenRouter API"]
    MODELS["External Language Models"]

    USER --> GATEWAY
    ADMIN --> GATEWAY

    GATEWAY --> AUTH
    GATEWAY --> DOC
    GATEWAY --> RET

    DOC --> PG
    DOC --> S3
    DOC --> MQ

    MQ --> WORKERS
    WORKERS --> S3
    WORKERS --> QDRANT
    WORKERS --> PG

    RET --> QDRANT
    RET --> REDIS
    RET --> LLM

    LLM --> OPENROUTER
    OPENROUTER --> MODELS

    AUTH --> PG
    GATEWAY --> REDIS
    ```
