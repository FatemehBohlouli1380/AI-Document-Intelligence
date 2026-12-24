```mermaid
flowchart TB
    USER["React Frontend"]

    subgraph GATEWAY["API Gateway"]
        ROUTING["Request Routing"]
        RATE["Rate Limiting"]
        AUTH_CHECK["Authentication Validation"]
    end

    subgraph AUTH["Authentication and User Service"]
        LOGIN["Authentication Management"]
        RBAC["Role-Based Access Control"]
        USER_MGMT["User Management"]
    end

    subgraph DOC["Document Service"]
        UPLOAD["Document Upload"]
        VALIDATION["File Validation"]
        METADATA["Document Metadata Management"]
    end

    subgraph PROCESSING["Processing Orchestrator"]
        JOB["Job Management"]
        QUEUE["Queue Management"]
        STATUS["Processing Status Management"]
    end

    subgraph WORKERS["Document Processing Workers"]
        EXTRACT["Text Extraction and OCR"]
        CLEAN["Text Cleaning and Chunking"]
        EMBED["Embedding Generation"]
    end

    subgraph RAG["Retrieval and RAG Service"]
        RETRIEVAL["Vector Retrieval"]
        CONTEXT["Context Construction"]
        CITATION["Citation and Source Mapping"]
        CACHE["Semantic and Exact Cache"]
    end

    subgraph LLM["LLM Request Management Service"]
        REGISTRY["Model Registry"]
        SELECT["Model and Provider Selection"]
        POLICY["Cost and ZDR Policy Filtering"]
        FAILOVER["Retry and Fallback Management"]
    end

    USER --> ROUTING
    ROUTING --> AUTH_CHECK
    AUTH_CHECK --> LOGIN
    LOGIN --> RBAC

    ROUTING --> UPLOAD
    UPLOAD --> VALIDATION
    VALIDATION --> METADATA
    METADATA --> JOB

    JOB --> QUEUE
    QUEUE --> EXTRACT
    EXTRACT --> CLEAN
    CLEAN --> EMBED

    EMBED --> RETRIEVAL
    RETRIEVAL --> CONTEXT
    CONTEXT --> CITATION
    RETRIEVAL --> CACHE

    CONTEXT --> REGISTRY
    REGISTRY --> SELECT
    SELECT --> POLICY
    POLICY --> FAILOVER

    FAILOVER --> OPENROUTER["OpenRouter API"]
    OPENROUTER --> MODELS["External Language Models"]

    PG[("PostgreSQL Cluster")]
    S3[("S3 / MinIO Object Storage")]
    MQ[["RabbitMQ Cluster"]]
    QDRANT[("Qdrant Cluster")]
    REDIS[("Redis Cluster")]

    METADATA --> PG
    UPLOAD --> S3
    JOB --> MQ
    MQ --> QUEUE
    EXTRACT --> S3
    EMBED --> QDRANT
    RETRIEVAL --> QDRANT
    CACHE --> REDIS
    LOGIN --> PG
    REGISTRY --> PG
    ```
