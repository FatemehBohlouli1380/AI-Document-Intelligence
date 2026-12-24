# AI Document Intelligence
## Software Architecture Design Report

### 1. Introduction

#### 1.1 Project Overview

AI Document Intelligence is an intelligent document processing and question-answering system designed to help users extract, organize, search, and understand information from PDF and Word documents.

The system uses Artificial Intelligence and Retrieval-Augmented Generation (RAG) to provide answers based on the content of uploaded documents.

Users can upload their documents, ask questions about their content, receive summarized information, and view relevant sources and page references supporting the generated answers.

#### 1.2 Project Objectives

The main objectives of the system are:

- Support uploading PDF and Word documents.
- Extract text from digital and scanned documents using text extraction and OCR.
- Divide extracted text into smaller chunks for efficient processing.
- Generate vector embeddings and store them for semantic search.
- Retrieve relevant document sections based on user questions.
- Generate context-aware answers using Large Language Models (LLMs).
- Provide references to relevant document pages and sections.
- Support asynchronous document processing.
- Maintain privacy, security, and user data isolation.

#### 1.3 Scope of the Architecture Design

This report focuses on the software architecture and design decisions of the AI Document Intelligence system.

It describes the main system components, document processing pipeline, RAG architecture, model management strategy, asynchronous processing, and privacy controls.

The proposed architecture is designed to support an initial scale of approximately 10,000 users and provide a migration path toward supporting up to 1 million users.

The report focuses on architectural design rather than implementing the complete software system.
### 2. Overall System Architecture

#### 2.1 Architecture Overview

The AI Document Intelligence system follows a modular architecture that separates document management, processing, retrieval, model communication, and user authentication.

The architecture is designed to support scalability, maintainability, and efficient resource utilization.

At the initial scale of approximately 10,000 users (K10), the system uses a Modular Monolith architecture based on FastAPI. As the number of users and processing requirements increase, the architecture can gradually evolve into a Service-Oriented Architecture (SOA) to support approximately 1 million users (M1).

#### 2.2 Main System Components

The main components of the system are:

- **React Frontend:** Provides the user interface for document uploads, question submission, and displaying generated answers.
- **FastAPI Backend:** Handles application requests and coordinates the main business logic.
- **Authentication and RBAC:** Manages user authentication and role-based access control.
- **Document Management:** Handles document uploads, file validation, and document metadata.
- **RAG Orchestration:** Coordinates document retrieval and answer generation.
- **Document Processing Workers:** Perform resource-intensive tasks such as OCR, text extraction, chunking, and embedding generation.
- **LLM Request Service:** Manages communication with language models through OpenRouter.
- **Model Registry:** Maintains information about available language models and their configurations.

#### 2.3 Data Storage Components

The system uses different storage technologies according to the type of information being managed:

- **PostgreSQL:** Stores user information, document metadata, and processing status.
- **Object Storage (S3/MinIO):** Stores original uploaded documents.
- **Qdrant:** Stores vector embeddings and associated chunk metadata for semantic search.
- **Redis:** Provides caching and temporary data storage.

Each storage component has a specific responsibility, helping the system manage different types of data efficiently.

#### 2.4 Scalability Strategy

The architecture supports gradual growth from approximately 10,000 users (K10) to 1 million users (M1).

**K10 Architecture:**

At the initial scale, the system follows a Modular Monolith architecture based on FastAPI. A Load Balancer distributes incoming requests to the backend. The main responsibilities, including Authentication, Document Management, Processing, RAG, and LLM Request Management, are organized into separate internal modules.

Document processing is handled by independent workers through RabbitMQ. PostgreSQL, Redis, Qdrant, and Object Storage provide the required data storage and caching capabilities.

**M1 Architecture:**

At the larger scale, the system gradually evolves into a Service-Oriented Architecture. An API Gateway handles request routing and rate limiting. Main modules can be extracted into independent services, including Authentication, Document Management, Processing Orchestration, Retrieval and RAG, and LLM Request Management.

Scalability is improved through multiple infrastructure strategies:

- Worker pools can scale horizontally based on processing workload and queue depth.
- PostgreSQL can use read replicas and partitioning.
- Redis can be deployed as a Redis Cluster.
- Qdrant can use sharding and replication.
- RabbitMQ can be deployed in a clustered configuration with quorum queues.
- Independent services can scale according to their resource requirements.

This gradual migration reduces operational complexity at the initial scale while providing a path toward higher availability, performance, and scalability at M1.
The transition from K10 to M1 is incremental rather than a complete architectural replacement. Services are extracted from the Modular Monolith based on scalability requirements, operational complexity, and independent deployment needs. This approach avoids introducing unnecessary distributed-system complexity before it is justified by the workload.

#### 2.5 Component Interaction

Users interact with the system through the React Frontend. Requests are sent to the FastAPI Backend, where authentication and access permissions are checked.

Document-related requests are handled by Document Management, while questions about uploaded documents are coordinated by RAG Orchestration.

The backend communicates with the appropriate storage components and external language model provider to process requests and return results to users.
#### 2.6 Architectural Quality Attributes

The architecture is designed to satisfy several key quality attributes:

- **Scalability:** The system supports horizontal scaling of backend services and document processing workers as the workload increases from K10 to M1.
- **Availability:** Critical application components use appropriate redundancy, health monitoring, retry mechanisms, and fallback strategies to reduce service interruptions.
- **Performance:** Interactive question-answering requests are designed to provide low response latency, while resource-intensive document processing is performed asynchronously.
- **Security and Privacy:** Authentication, role-based access control, tenant isolation, and provider privacy policies protect user documents and generated responses.
- **Maintainability:** Modular boundaries, centralized model configuration, and documented architectural decisions make the system easier to maintain and evolve.
- **Cost Efficiency:** Model routing, caching, token quotas, and budget monitoring help control LLM usage costs.
#### 2.7 Non-Functional Requirements (NFRs)

The following non-functional requirements define the target performance, availability, scalability, and privacy characteristics of the system.

| Quality Attribute | Requirement | Target |
|---|---|---|
| Time to First Token (TTFT) | P95 latency | ≤ 3 seconds |
| Time to First Token (TTFT) | P99 latency | ≤ 6 seconds |
| End-to-End Response Latency | P95 latency | ≤ 15 seconds |
| End-to-End Response Latency | P99 latency | ≤ 30 seconds |
| Retrieval Performance | P95 latency | &lt; 500 ms |
| Availability | K10 deployment | 99.9% SLA |
| Availability | M1 deployment | 99.95% SLA |
| Exact/Semantic Cache Hit Rate | K10 target | ≥ 30% |
| Exact/Semantic Cache Hit Rate | M1 target | ≥ 40% |

**Security and Privacy Requirements:**

- All communication between system components and external providers must use encrypted connections.
- Stored documents and sensitive metadata must be protected through appropriate encryption and access-control mechanisms.
- Tenant isolation must be enforced across document storage, metadata, vector retrieval, and caching.
- Provider selection must respect configured Zero Data Retention (ZDR) and geographic restrictions.
- User documents and generated responses must only be accessible to authorized users.

**Scalability and Resource Management:**

- Backend services and document-processing workers must support horizontal scaling.
- Queue capacity and worker concurrency must be monitored to prevent uncontrolled resource consumption.
- LLM usage must be controlled through token quotas, model routing, caching, and budget monitoring.

These targets are architectural objectives and should be validated through performance testing and operational monitoring before being treated as achieved production guarantees.
#### 2.8 LLM Budget and Cost Constraints

The system uses a centralized cost-management strategy to control language model usage and prevent unexpected expenses.

The monthly LLM budget is managed through configurable limits at three levels:

- **Per-user limits:** Daily and monthly token quotas restrict excessive individual usage.
- **Tenant-level limits:** Each tenant can have configurable usage limits based on its subscription or allocation.
- **Global system budget:** A configurable monthly spending threshold is monitored to control total LLM expenses.

The initial capacity model provides the following illustrative monthly LLM cost estimates:

| Deployment Scale | Estimated Monthly LLM Cost |
|---|---:|
| K10 (10,000 users) | $640.50 |
| K100 (100,000 users) | $5,947.50 |
| M1 (1,000,000 users) | $54,900 |

These estimates are based on the assumed workload, token consumption, cache hit rates, and illustrative model pricing. They are forecasts rather than approved budget limits or guaranteed provider prices.

The system monitors token consumption and estimated spending through the LLM Request Management component. Configurable warning thresholds and enforcement policies help prevent budget overruns.

Cost optimization is supported through model routing, exact and semantic response caching, token quotas, and provider selection based on price, capability, and availability.
#### 2.9 Capacity Planning and Load Management

The system uses capacity planning to estimate infrastructure requirements at different growth stages.

The initial deployment targets approximately 10,000 registered users. As adoption increases, the architecture evolves to support 100,000 and eventually 1,000,000 registered users.

Capacity planning considers the following workload characteristics:

- Daily Active Users (DAU).
- Average requests per active user.
- Peak concurrent requests.
- Input and output token consumption.
- Database operations per second.
- Document-processing queue throughput.
- Cache hit rate.
- Background worker concurrency.

The capacity estimates are illustrative planning assumptions and should be validated through load testing and production monitoring.

**Load Management Strategy:**

- Interactive requests receive priority over non-urgent background processing.
- API rate limiting controls incoming request rates.
- RabbitMQ queues absorb temporary workload spikes.
- Worker pools scale horizontally according to queue depth and processing demand.
- Database, cache, and vector database resources are monitored independently.
- Admission control and backpressure prevent the system from accepting more work than available resources can safely process.

These mechanisms help maintain predictable response times and system stability as workload increases.
#### 2.10 Monitoring and Observability

The system requires centralized monitoring and observability to detect failures, identify performance bottlenecks, and maintain service reliability.

The monitoring strategy covers the following areas:

- **Application Performance:** Monitor API response times, TTFT, P95/P99 latency, and request error rates.
- **LLM Usage and Cost:** Track token consumption, model selection, provider costs, quota usage, and monthly budget utilization.
- **Background Processing:** Monitor RabbitMQ queue depth, job processing time, worker utilization, retry counts, and failed jobs.
- **Infrastructure Health:** Monitor CPU, memory, database performance, Redis availability, and Qdrant resource utilization.
- **Availability and Failover:** Track provider errors, HTTP 429 and 402 responses, circuit breaker states, and fallback frequency.

Centralized logs, metrics, and distributed tracing help correlate requests across backend components and external LLM providers.

Alerts should be configured for critical conditions, including sustained latency increases, provider failures, queue backlogs, abnormal token consumption, and approaching budget limits.

Monitoring data should support capacity planning, troubleshooting, and continuous improvement as the system evolves from K10 to M1.
### 3. Document Upload and Processing Pipeline

#### 3.1 Document Upload

Users upload PDF or Word documents through the React Frontend.

The FastAPI Backend receives the uploaded files and performs initial validation, including file type, file size, and access permissions.

After validation, the original document is stored in Object Storage (S3/MinIO), while its metadata and processing status are recorded in PostgreSQL.

#### 3.2 Asynchronous Processing

Document processing can require significant computational resources, especially when OCR and embedding generation are involved.

To avoid keeping users waiting, the system uses an asynchronous processing pipeline based on RabbitMQ.

After storing the document, the backend publishes a processing job to RabbitMQ and immediately returns an acknowledgment to the frontend.

Document Processing Workers consume these jobs and process documents independently of the main API request.
Each processing job contains the document identifier and the information required by workers to retrieve the original file and update its processing status. The actual document content is not transferred through RabbitMQ; workers retrieve the file directly from Object Storage using its storage reference.

#### 3.3 Text Extraction and OCR

Workers identify the document type and extract its textual content.

For digital PDF and Word files, the system uses appropriate text extraction methods.

For scanned PDF pages or image-based documents, Optical Character Recognition (OCR) is applied when necessary to recognize text from images.

The extracted text is then cleaned and prepared for further processing.

#### 3.4 Chunking and Embedding Generation

The extracted text is divided into smaller sections called chunks.

Chunking helps the retrieval system identify relevant parts of a document instead of processing the entire document for every question.

Each chunk is converted into a numerical vector representation called an embedding.

The generated embeddings, together with relevant metadata such as document identifiers, page numbers, and chunk identifiers, are stored in Qdrant.

#### 3.5 Processing Status and Completion

During processing, the system updates the document status in PostgreSQL.

The frontend can periodically check the processing status and inform the user when the document becomes available for search and question answering.

The original document remains in Object Storage, while its extracted content and vector representations are used by the retrieval system.
If a processing task fails, the system records the failure status and relevant error information in PostgreSQL. Retry mechanisms can be used for temporary failures, while repeatedly failing jobs can be moved to a dead-letter queue for further investigation. Users are informed when document processing cannot be completed successfully.
#### 3.6 Interactive and Background Processing Separation

The system separates workloads into two main categories to improve resource utilization and user experience.

**Interactive Workloads:**

Interactive workloads include user actions that require a timely response, such as:

- Asking questions about uploaded documents.
- Retrieving relevant document chunks.
- Generating answers through an LLM.
- Streaming generated responses to the frontend.

These requests are handled through the API and RAG services, with priority given to low latency and responsive user interaction.

**Background and Batch Workloads:**

Background workloads include resource-intensive operations that do not require an immediate response, such as:

- Document text extraction and OCR.
- Text cleaning and chunking.
- Embedding generation.
- Bulk document ingestion and reprocessing.

These tasks are submitted to RabbitMQ and processed by independent worker pools.

Separating interactive and background workloads prevents long-running document processing tasks from unnecessarily delaying user-facing requests. Worker concurrency and queue capacity can be managed independently according to system load.
### 4. Retrieval-Augmented Generation (RAG) Architecture

#### 4.1 RAG Overview

The system uses Retrieval-Augmented Generation (RAG) to generate answers based on the content of uploaded documents.

Instead of relying only on the language model's internal knowledge, the system retrieves relevant document sections and provides them as context for answer generation.

This approach helps produce more relevant and document-grounded responses.

#### 4.2 Query Processing and Retrieval

When a user submits a question, the React Frontend sends it to the FastAPI Backend.

The RAG Orchestration module coordinates the following steps:

1. The user's question is converted into an embedding.
2. The Retrieval Service searches Qdrant for semantically relevant document chunks.
3. Access permissions are checked to ensure that retrieved information belongs to documents the user is authorized to access.
4. The most relevant chunks and their metadata are collected as context.
5. Retrieval queries must include the appropriate tenant and document access filters to prevent unauthorized information from being retrieved. These filters are applied during vector search in Qdrant, ensuring that users can only retrieve content from documents they are permitted to access.

If no sufficiently relevant chunks are found, the system should avoid generating unsupported document-based answers and inform the user that the available documents do not contain sufficient information to answer the question.

#### 4.3 Answer Generation

The retrieved chunks are combined with the user's question and sent to the LLM Request Service.

The LLM Request Service communicates with the selected language model through OpenRouter.

The language model generates an answer using the retrieved document content as context.

The generated response is then returned to the backend and displayed in the frontend.
Before initiating a new LLM generation request, the RAG Orchestration module checks the application-level cache for an existing response. Exact caching is used for identical queries, while semantic caching can identify sufficiently similar questions under the same tenant and document-access scope.

When a valid cache entry is found, the system can return the cached answer and its associated source references without sending another request to the LLM. Cache entries must respect tenant isolation and access permissions to prevent information leakage between users or tenants.
For interactive question-answering requests, the system supports response streaming. Instead of waiting for the entire answer to be generated, the LLM Request Service forwards generated tokens incrementally through the backend to the React Frontend.

This approach allows users to see the beginning of an answer earlier and improves perceived responsiveness. The system also monitors Time to First Token (TTFT) and overall response latency to evaluate streaming performance.
Before sending the retrieved context to the language model, the RAG Orchestration module selects and organizes the most relevant chunks according to their relevance scores and the model's context window.

The system limits the amount of retrieved content to avoid exceeding the selected model's context capacity. When necessary, less relevant chunks are excluded while preserving the most useful information for answer generation.

This strategy helps control token consumption, reduce response latency, and improve the relevance of generated answers.
#### 4.4 Source and Page References

The system maintains metadata for each document chunk, including its document identifier, page number, and chunk identifier.

The Citation and Source Mapping component uses this metadata to associate generated answers with their supporting document sections.

As a result, users can view relevant source references and page numbers alongside generated answers.

This improves transparency and allows users to verify the information provided by the system.
### 5. Model Management and Version Compatibility

#### 5.1 Model Registry

The system uses a centralized Model Registry to maintain information about available language models.

The registry stores model identifiers, providers, versions, capabilities, context window limits, costs, and availability information.

This centralized approach makes model management easier and avoids hardcoding model configurations throughout the application.
The Model Registry also maintains operational metadata for approved models, including evaluation status, activation status, and the date of the latest compatibility review. Model performance and provider reliability are monitored over time to support informed routing decisions and controlled model updates.
#### 5.2 Model Selection

The Model Selection component selects an appropriate model based on predefined policies and system requirements.

Selection criteria may include:

- Model capabilities and supported tasks.
- Context window size.
- Response quality.
- Usage cost.
- Provider availability.

The LLM Request Service sends requests to the selected model through OpenRouter.
Model selection follows a configurable routing policy that balances response quality, estimated token cost, latency, and provider availability. Privacy and geographic eligibility requirements are treated as mandatory constraints rather than optional optimization criteria. Among eligible models, the system selects the most appropriate option according to the request complexity and configured routing priorities.
#### 5.3 Model Versioning and Compatibility

Language models may change over time, and different versions may have different capabilities or response formats.

The system maintains model version information and uses controlled update procedures to reduce compatibility risks.

Before activating a new model version, its capabilities and compatibility with the existing application should be validated.

#### 5.4 Fallback and Reliability

If the selected model becomes unavailable or fails to process a request, the system can use a predefined fallback model when appropriate.
The fallback model must satisfy the application's minimum capability, context window, output schema, and tool-calling requirements. It must also comply with the applicable privacy, Zero Data Retention (ZDR), and geographic processing policies. This ensures that switching to a fallback model does not introduce compatibility or data protection risks.
Model updates should be monitored and tested to maintain consistent system behavior.

The Model Registry and version compatibility mechanisms improve maintainability, reliability, and flexibility when integrating new language models.
#### 5.5 JSON and Tool-Calling Schema Compatibility

Different language models and providers may generate different JSON structures or tool-calling formats, even when they receive similar prompts. This issue is known as schema drift and can cause integration errors when switching models or providers.

To reduce this risk, the system uses the following controls:

- **Canonical Output Schema:** The application defines a standard internal JSON schema for structured LLM responses.
- **Schema Validation:** Every structured response is validated against the expected schema before being processed.
- **Tool-Calling Validation:** Tool names, required parameters, argument types, and permission rules are checked before executing any tool.
- **Response Normalization:** Provider-specific response formats are converted into the application's standard internal representation.
- **Controlled Error Handling:** Invalid responses may trigger a limited retry or a safe fallback model. Responses that remain invalid are rejected and logged.

These mechanisms reduce compatibility risks and prevent provider-specific output changes from directly affecting application components.
#### 5.6 Model Evaluation Before Replacement

Before replacing an existing language model or activating a new model version, the candidate model must be evaluated to ensure that it meets the system's functional and non-functional requirements.

The evaluation process includes:

- **Answer Quality:** Evaluate response accuracy, relevance, groundedness, and citation correctness using a fixed evaluation dataset.
- **Schema Compatibility:** Test JSON output validity, required fields, and tool-calling correctness.
- **Performance:** Measure response latency, Time to First Token (TTFT), and request failure rate.
- **Cost Efficiency:** Compare input and output token consumption and estimated request costs.
- **Safety and Privacy:** Verify that the candidate model complies with the system's safety policies, data handling requirements, and applicable privacy restrictions.

The candidate model's results should be compared with the currently active model (baseline). A new model should only be activated if it meets the predefined acceptance criteria.

A staged rollout, such as a limited canary deployment, can reduce the risk of introducing compatibility or performance problems. If monitoring reveals significant quality degradation, increased errors, or unexpected costs, the system should support rollback to the previously approved model.

This controlled evaluation process helps maintain response quality, compatibility, reliability, and predictable operating costs during model updates.
#### 5.7 Zero Data Retention and Geographic Restrictions

Model selection must consider data privacy, retention policies, and geographic processing requirements in addition to cost and performance.

The system uses privacy policies to determine which models and providers are eligible to process each request.

The following controls are applied:

- **Zero Data Retention (ZDR):** For requests containing sensitive documents, the system should prefer providers whose Zero Data Retention eligibility and terms have been verified.
- **Provider Eligibility:** The Model Registry stores relevant privacy and data-retention information for each approved provider and model.
- **Geographic Restrictions:** Provider and model selection must respect the data residency requirements of each tenant. Requests must only be routed to providers and processing regions permitted by the applicable policy.
- **Policy Enforcement:** Before sending a request to OpenRouter, the LLM Request Service checks whether the selected provider and model satisfy the required privacy and geographic restrictions.
- **Policy Updates:** Provider retention terms, ZDR eligibility, and supported processing regions must be reviewed periodically because these conditions may change.

If no eligible provider or model is available, the system should reject the request safely rather than route sensitive data through an unapproved provider.

These controls help protect document confidentiality and ensure that model selection follows the system's privacy and data residency requirements.
### 6. Security, Privacy, and Zero Data Retention (ZDR)

#### 6.1 Authentication and Access Control

The system uses Authentication and Role-Based Access Control (RBAC) to manage user access.

Users must be authenticated before accessing protected resources.

The backend verifies user permissions before allowing access to documents, search results, or generated responses.

#### 6.2 Tenant Isolation

The architecture supports tenant-based data isolation.

A Tenant ID is associated with relevant records and operations across PostgreSQL, Qdrant, and Redis.

This ensures that users can only access documents and information belonging to their authorized tenant.

#### 6.3 Data Protection

Original documents are stored in Object Storage, while document metadata and vector representations are maintained in their respective storage systems.

Access to these resources is controlled by the backend.

The system should use secure communication channels and appropriate access controls to protect data during storage and transmission.
Data protection is enforced through encryption at rest and encryption in transit. Communication between the frontend, backend, databases, storage services, and external providers must use secure protocols such as HTTPS/TLS where applicable.

Stored documents, database records, and cached sensitive information should be protected using appropriate encryption mechanisms. Access credentials, API keys, and provider secrets must be stored securely and must not be exposed in application code, logs, or client-side components.
Uploaded documents must undergo security validation before entering the processing pipeline. The system should validate file types, enforce file size limits, and apply appropriate malware scanning where supported.

Document processing workers should operate with restricted permissions and should not execute embedded scripts or active content from uploaded files. Extracted document content must also be treated as untrusted input when constructing prompts for language models to reduce the risk of prompt injection and unauthorized tool execution.
#### 6.4 Zero Data Retention (ZDR)

The system considers Zero Data Retention (ZDR) policies when sending document content to external language model providers.

The LLM Request Service applies ZDR policy filtering before forwarding requests through OpenRouter.

When required, only providers and models that satisfy the configured data retention requirements should be selected.

This approach helps reduce the risk of unnecessary retention of sensitive document content by external providers.

Provider ZDR capabilities, data retention terms, and geographic processing restrictions must be verified before a provider is considered eligible. These policies should be reviewed periodically because provider terms and capabilities may change. If no eligible provider satisfies the required privacy constraints, the system should reject the request rather than route sensitive content to a non-compliant provider.
#### 6.5 Privacy Considerations

The architecture follows the principle of minimizing unnecessary data exposure.

Only the information required for processing and answer generation should be shared with external services.

Privacy requirements, access permissions, and provider data retention policies should be reviewed and enforced throughout the system lifecycle.
The system should also define document retention and deletion policies. When a user or authorized administrator requests document deletion, the system must remove the original file and its associated metadata, extracted content, vector embeddings, and relevant cache entries according to the applicable retention policy.

Deletion operations should be coordinated across Object Storage, PostgreSQL, Qdrant, and Redis to prevent outdated or unauthorized document information from remaining accessible.
The system should maintain an auditable record of document deletion requests and their processing status. Deletion workflows should include verification steps to confirm that the original files, metadata, extracted content, vector embeddings, and relevant cache entries have been removed successfully. If deletion from any storage component fails, the system should retry the operation and report the failure for administrative review.
### 7. Architectural Decisions and Design Considerations

#### 7.1 Modular Monolith for the Initial Architecture

A Modular Monolith based on FastAPI was selected for the initial system architecture.

This approach keeps deployment and maintenance relatively simple while separating the main application responsibilities into independent modules.

It also provides a clear foundation for future architectural evolution.

#### 7.2 Asynchronous Document Processing

RabbitMQ was selected as the message broker for asynchronous document processing.

This decision separates resource-intensive processing tasks from user-facing API requests and allows processing workers to scale independently.

#### 7.3 Model Management Decisions

A centralized Model Registry was selected to manage available language models and their configurations.

Controlled model versioning and compatibility validation were also considered necessary to reduce the risks associated with model updates.

These decisions are documented in the following Architecture Decision Records (ADRs):

- ADR-01: Model Registry and Selection
- ADR-02: Model Versioning and Compatibility

#### 7.3.1 Cost Management Decisions

Cost-based model routing and token quota enforcement were selected to control LLM usage costs and prevent uncontrolled resource consumption.

The system considers model pricing, request complexity, provider availability, and configured budget limits when selecting language models.

These decisions are documented in the following ADRs:

- ADR-03: Cost-Based Model Routing
- ADR-04: Token Quota and Budget Enforcement

#### 7.3.2 Availability and Reliability Decisions

A two-layer provider failover strategy was selected to improve the availability of LLM services.

The architecture combines provider-level fallback mechanisms with application-level circuit breakers, retry policies, and backpressure to handle provider failures and traffic spikes.

These decisions are documented in the following ADRs:

- ADR-05: Provider Failover and Circuit Breaker
- ADR-06: Backpressure and Traffic Management
#### 7.4 Storage Technology Decisions

Different storage technologies were selected according to their responsibilities:

- PostgreSQL for structured data and document metadata.
- S3/MinIO for original document storage.
- Qdrant for vector embeddings and semantic retrieval.
- Redis for caching and temporary data.

This separation allows each storage component to serve its intended purpose.

#### 7.5 Future Scalability

The architecture provides a migration path from a Modular Monolith to a Service-Oriented Architecture.

Independent services, scalable worker pools, database replication, and distributed storage components can be introduced as system requirements grow.

These design considerations aim to balance implementation simplicity, performance, maintainability, and future scalability.
### 8. Conclusion

This report presented the proposed software architecture for the AI Document Intelligence system.

The architecture combines document processing, asynchronous task execution, vector-based retrieval, and Large Language Models to provide intelligent document understanding and question answering.

The use of a Modular Monolith for the initial architecture provides a manageable foundation, while the proposed migration toward a Service-Oriented Architecture supports future growth.

The design also considers important requirements such as source and page references, model version compatibility, tenant isolation, security, and Zero Data Retention policies.

Overall, the proposed architecture aims to provide a scalable, maintainable, and privacy-aware foundation for an intelligent document processing system.

The architecture also incorporates cost governance, provider availability management, and capacity planning to support predictable operation at different growth stages. Model routing, token quotas, caching, failover mechanisms, and backpressure policies help balance performance, reliability, and operational costs. The capacity and cost estimates provide an initial basis for evaluating infrastructure requirements as the system scales from K10 to M1.
### Appendix A. Related Architecture Artifacts

The following artifacts provide additional details about the proposed system architecture:

#### Component Diagrams

- [Document Processing Architecture](../diagrams/01-document-processing-architecture.md)
- [RAG and Model Management Architecture](../diagrams/02-rag-model-management.md)
- [K10 Context Diagram](../diagrams/04-k10-context-diagram.md)
- [K10 Container Diagram](../diagrams/05-k10-container-diagram.md)
- [K10 Component Diagram](../diagrams/06-k10-component-diagram.md)
- [M1 Context Diagram](../diagrams/07-m1-context-diagram.md)
- [M1 Container Diagram](../diagrams/08-m1-container-diagram.md)
- [M1 Component Diagram](../diagrams/09-m1-component-diagram.md)

#### Sequence Diagrams

- [Async Batch Pipeline Sequence](../diagrams/03-async-batch-pipeline-sequence.md)
- [Interactive Streaming Sequence](../diagrams/10-interactive-streaming-sequence.md)
- [Provider Error and Fallback Sequence](../diagrams/11-provider-error-fallback-sequence.md)

#### OpenRouter Governance and Capacity Artifacts

- [OpenRouter Cost Management](OPENROUTER-COST-MANAGEMENT.md)
- [OpenRouter Availability Management](OPENROUTER-AVAILABILITY-MANAGEMENT.md)
- [Capacity and Cost Estimation](CAPACITY-AND-COST-ESTIMATION.md)

#### Architecture Decision Records

- [ADR-01: Model Registry and Selection](ADR-01-model-registry-and-selection.md)
- [ADR-02: Model Versioning and Compatibility](ADR-02-model-versioning-and-compatibility.md)
- [ADR-03: Cost-Based Model Routing](ADR-03-cost-based-model-routing.md)
- [ADR-04: Token Quota and Budget Enforcement](ADR-04-token-quota-and-budget-enforcement.md)
- [ADR-05: Provider Failover and Circuit Breaker](ADR-05-provider-failover-and-circuit-breaker.md)
- [ADR-06: Backpressure and Traffic Management](ADR-06-backpressure-and-traffic-management.md)
