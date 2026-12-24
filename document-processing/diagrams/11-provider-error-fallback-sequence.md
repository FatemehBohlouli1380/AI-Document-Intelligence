```mermaid
sequenceDiagram
    actor User
    participant FE as React Frontend
    participant API as FastAPI Backend
    participant LLM as LLM Request Service
    participant OR as OpenRouter
    participant P1 as Primary Model Provider
    participant P2 as Fallback Model Provider
    participant CB as Circuit Breaker

    User->>FE: Ask question
    FE->>API: Submit question
    API->>LLM: Generate response request
    LLM->>CB: Check provider circuit state

    alt Circuit is Open
        CB-->>LLM: Primary provider unavailable
        LLM->>OR: Request using fallback model
        OR->>P2: Forward request
        P2-->>OR: Return generated response
        OR-->>LLM: Return response
    else Circuit is Closed
        CB-->>LLM: Primary provider available
        LLM->>OR: Request primary model
        OR->>P1: Forward request

        alt Primary provider succeeds
            P1-->>OR: Return generated response
            OR-->>LLM: Return response
            LLM->>CB: Record successful request
        else Provider error or timeout
            P1-->>OR: Return error
            OR-->>LLM: Return provider error

            alt Retry is allowed
                LLM->>OR: Retry with exponential backoff
                OR->>P1: Forward retry request
                P1-->>OR: Return response or error
                OR-->>LLM: Return retry result
            else Retry limit reached
                LLM->>CB: Record provider failure
                LLM->>OR: Request fallback model
                OR->>P2: Forward fallback request
                P2-->>OR: Return generated response
                OR-->>LLM: Return fallback response
            end
        end
    end

    LLM-->>API: Return final response
    API-->>FE: Stream response
    FE-->>User: Display answer
