# 03 - Async Batch Pipeline Sequence Diagram

## Sequence Diagram: Asynchronous Document Processing

This diagram illustrates how an uploaded document is processed asynchronously, from file upload to text extraction, chunking, embedding generation, and vector storage.

```mermaid
sequenceDiagram
    actor User
    participant FE as React Frontend
    participant API as FastAPI Backend
    participant DB as PostgreSQL
    participant OS as Object Storage
    participant MQ as RabbitMQ
    participant Worker as Processing Worker
    participant OCR as OCR and Text Extraction
    participant EMB as Embedding Service
    participant Q as Qdrant

    User->>FE: Select and upload document
    FE->>API: Send document
    API->>API: Validate file
    API->>OS: Store original document
    OS-->>API: Return file reference
    API->>DB: Save document metadata
    API->>MQ: Publish processing job
    API-->>FE: Return upload accepted
    FE-->>User: Show processing status

    MQ->>Worker: Deliver processing job
    Worker->>OS: Retrieve original document
    OS-->>Worker: Return document file
    Worker->>OCR: Extract text
    OCR-->>Worker: Return extracted text
    Worker->>Worker: Clean and split text into chunks
    Worker->>EMB: Generate embeddings
    EMB-->>Worker: Return embedding vectors
    Worker->>Q: Store vectors and chunk metadata
    Q-->>Worker: Confirm storage
    Worker->>DB: Update processing status
    DB-->>Worker: Confirm status update

    FE->>API: Request document status
    API->>DB: Read processing status
    DB-->>API: Return current status
    API-->>FE: Return processing status
    FE-->>User: Display completed status
