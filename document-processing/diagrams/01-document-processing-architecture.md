
# 01 - Document Processing Architecture

## Component Diagram 1: Document Upload and Processing

This diagram illustrates the architecture of document upload, text extraction, and asynchronous document processing.

```mermaid
flowchart TB
    U["User"]

    subgraph API["FastAPI Backend"]
        DM["Document Management"]
        VAL["File Validation"]
    end

    OS[("Object Storage<br/>S3 / MinIO")]
    DB[("PostgreSQL<br/>Document Metadata")]
    MQ[["RabbitMQ<br/>Processing Queue"]]

    subgraph WORKERS["Document Processing Workers"]
        W["Processing Worker"]
        DET["File Type Detection"]
        EXT["Text Extraction<br/>PDF / Word"]
        OCR["OCR<br/>Scanned Pages"]
        CLEAN["Text Cleaning"]
        CHUNK["Chunking"]
        EMB["Embedding Generation"]

        W --> DET
        DET --> EXT
        EXT --> CLEAN
        EXT -.->|"If scanned or text unavailable"| OCR
        OCR --> CLEAN
        CLEAN --> CHUNK
        CHUNK --> EMB
    end

    Q[("Qdrant<br/>Vector Database")]

    U --> DM
    DM --> VAL
    VAL --> OS
    VAL --> DB
    VAL --> MQ

    MQ --> W
    W --> OS
    EMB --> Q
    W --> DB
```

## Main Components

- **FastAPI Backend:** Receives uploaded documents and validates them.
- **Object Storage:** Stores original PDF and Word files.
- **PostgreSQL:** Stores document metadata and processing status.
- **RabbitMQ:** Sends asynchronous processing messages to workers.
- **Document Processing Workers:** Extract, clean, and prepare document text.
- **OCR:** Extracts text from scanned pages when necessary.
- **Chunking:** Divides extracted text into smaller sections.
- **Embedding Generation:** Converts text chunks into vector representations.
- **Qdrant:** Stores vectors and their associated metadata for later retrieval.
