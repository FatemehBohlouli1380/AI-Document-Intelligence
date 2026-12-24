```mermaid
sequenceDiagram
    actor User
    participant FE as React Frontend
    participant API as FastAPI Backend
    participant Cache as Redis Cache
    participant RAG as RAG Service
    participant Q as Qdrant
    participant LLM as LLM Request Service
    participant OR as OpenRouter
    participant Model as Language Model

    User->>FE: Ask question about document
    FE->>API: Send question
    API->>RAG: Process question
    RAG->>Cache: Check exact and semantic cache

    alt Cache Hit
        Cache-->>RAG: Return cached answer
        RAG-->>API: Return answer and citations
        API-->>FE: Stream cached response
        FE-->>User: Display answer
    else Cache Miss
        Cache-->>RAG: No cached result
        RAG->>Q: Retrieve relevant chunks
        Q-->>RAG: Return chunks and metadata
        RAG->>LLM: Send prompt with retrieved context
        LLM->>OR: Submit model request
        OR->>Model: Forward request
        Model-->>OR: Generate response tokens
        OR-->>LLM: Stream response tokens
        LLM-->>RAG: Forward response tokens
        RAG->>Cache: Store completed answer
        RAG-->>API: Stream answer and citations
        API-->>FE: Forward streaming response
        FE-->>User: Display response incrementally
    end
    ```
