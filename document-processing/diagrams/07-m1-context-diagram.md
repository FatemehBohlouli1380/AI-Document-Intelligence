```mermaid
flowchart TB
    USER["Users"]
    ADMIN["System Administrators"]

    PLATFORM["AI Document Intelligence Platform - M1"]

    OPENROUTER["OpenRouter API"]
    MODELS["External Language Models"]

    USER -->|"Upload Documents / Ask Questions"| PLATFORM
    ADMIN -->|"Manage Users / Monitor System"| PLATFORM

    PLATFORM -->|"LLM Requests"| OPENROUTER
    OPENROUTER -->|"Model Routing"| MODELS

    MODELS -->|"Generated Responses"| OPENROUTER
    OPENROUTER -->|"LLM Responses"| PLATFORM

    PLATFORM -->|"Results / Answers / Citations"| USER
    ```
