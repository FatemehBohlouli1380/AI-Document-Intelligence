```mermaid
flowchart TB
    USER["User"]
    ADMIN["System Administrator"]

    subgraph SYSTEM["AI Document Intelligence System - K10"]
        APP["AI Document Intelligence Platform"]
    end

    LLM["OpenRouter API"]
    MODEL["External Language Models"]

    USER -->|"Uploads documents and asks questions"| APP
    APP -->|"Returns summaries, answers and citations"| USER
    ADMIN -->|"Manages users and system configuration"| APP
    APP <-->|"LLM requests and responses"| LLM
    LLM <-->|"Model routing and inference"| MODEL
```
