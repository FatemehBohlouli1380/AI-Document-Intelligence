# Capacity and Cost Estimation

## 1. Introduction

This section estimates the infrastructure capacity and Large Language Model (LLM) costs of the AI Document Intelligence platform at three growth stages:

- K10: 10,000 registered users.
- K100: 100,000 registered users.
- M1: 1,000,000 registered users.

The estimates support infrastructure planning, capacity management, and budget decisions. All figures are planning assumptions and must be validated through load testing and actual provider pricing.

## 2. Workload Assumptions

The following assumptions are used for the initial estimation:

| Parameter | K10 | K100 | M1 |
|---|---:|---:|---:|
| Registered users | 10,000 | 100,000 | 1,000,000 |
| Daily Active Users (DAU) | 2,000 | 20,000 | 200,000 |
| Average LLM requests per active user/day | 5 | 5 | 5 |
| Daily LLM requests | 10,000 | 100,000 | 1,000,000 |
| Average input tokens/request | 4,000 | 4,000 | 4,000 |
| Average output tokens/request | 700 | 700 | 700 |
| Exact/Semantic response cache hit rate | 30% | 35% | 40%

The workload assumes 30 operating days per month. The exact/semantic response cache hit rate represents the percentage of requests served from the application-level response cache without sending a new generation request to the LLM. Therefore, cache hits reduce both input and output token consumption. Provider-side prompt caching is treated separately and is not included in the current cost reduction calculations.
## 3. LLM Token Consumption

Monthly token consumption is estimated using the following formulas:

- Monthly Requests = DAU × Requests per User per Day × 30
- Monthly Input Tokens = Monthly Requests × Average Input Tokens
- Monthly Output Tokens = Monthly Requests × Average Output Tokens
- Billable Input Tokens = Monthly Input Tokens × (1 − Exact/Semantic Cache Hit Rate)
- Billable Output Tokens = Monthly Output Tokens × (1 − Exact/Semantic Cache Hit Rate)
| Metric | K10 | K100 | M1 |
|---|---:|---:|---:|
| Monthly requests | 300,000 | 3,000,000 | 30,000,000 |
| Input tokens before cache | 1.2B | 12B | 120B |
| Output tokens before cache | 210M | 2.1B | 21B |
| Estimated billable input tokens | 840M | 7.8B | 72B |
| Estimated billable output tokens | 147M | 1.365B | 12.6B |

## 4. Peak Concurrency and Infrastructure Throughput

Peak concurrency represents the estimated maximum number of requests being processed simultaneously.

The following values are preliminary capacity targets:

| Metric | K10 | K100 | M1 |
|---|---:|---:|---:|
| Peak concurrent requests | 30 | 300 | 3,000 |
| Target database operations/second | 20 | 200 | 2,000 |
| Target queue throughput (jobs/second) | 5 | 50 | 500 |
| Worker scaling | Small worker pool | Multiple worker pools | Distributed autoscaling worker pools |

These targets include capacity headroom for traffic spikes and background document-processing workloads. They require validation through load testing.

## 5. Estimated Monthly OpenRouter Cost

For a simplified planning model, the following blended token prices are assumed:

- Input tokens: $0.50 per million tokens.
- Output tokens: $1.50 per million tokens.

These are illustrative blended rates, not guaranteed OpenRouter prices. Actual costs depend on the selected models, providers, routing policies, and applicable caching discounts.

Estimated monthly LLM cost:

**LLM Cost = (Input Tokens / 1,000,000 × Input Price) + (Output Tokens / 1,000,000 × Output Price)**

| Metric | K10 | K100 | M1 |
|---|---:|---:|---:|
| Input token cost | $420 | $3,900 | $36,000 |
| Output token cost | $220.50 | $2,047.50 | $18,900 |
| Estimated monthly LLM cost | $640.50 | $5,947.50 | $54,900 |

The calculation assumes that exact/semantic response cache hits eliminate the corresponding LLM generation requests, reducing both billable input and output tokens. Provider-side prompt caching discounts are not included in these estimates. Actual costs may be lower when providers offer prompt caching discounts or when more efficient models are selected.
## 6. Estimated Monthly Infrastructure Cost

The following infrastructure estimates cover application hosting, databases, storage, message queues, monitoring, and supporting services.

| Infrastructure Component | K10 | K100 | M1 |
|---|---:|---:|---:|
| Application and API services | Included | Included | Included |
| Database and vector storage | Included | Included | Included |
| Workers and message queue | Included | Included | Included |
| Cache and monitoring | Included | Included | Included |
| Estimated total monthly infrastructure cost | $1,500 | $8,000 | $45,000 |

These are preliminary budget allowances rather than vendor quotations. Actual infrastructure costs depend on deployment region, resource specifications, storage retention, redundancy, and traffic patterns.

## 7. Total Estimated Monthly Cost

| Cost Category | K10 | K100 | M1 |
|---|---:|---:|---:|
| Infrastructure | $1,500 | $8,000 | $45,000 |
| OpenRouter LLM usage | $640.50 | $5,947.50 | $54,900 |
| **Estimated monthly total** | **$2,140.50** | **$13,947.50** | **$99,900** |

The estimates show that LLM usage becomes a major operating expense as the platform grows. Therefore, model routing, caching, quotas, and budget monitoring are essential architectural capabilities.

## 8. Cost Optimization and Capacity Planning

The platform applies the following strategies to control operating costs:

1. Route simple tasks to lower-cost models.
2. Use exact and semantic response caching to avoid repeated LLM generation requests, and apply provider-side prompt caching where supported to reduce input token costs.
3. Apply per-user and per-tenant token quotas.
4. Scale document-processing workers independently from interactive services.
5. Use database replicas and partitioning as data volume increases.
6. Monitor queue depth, request latency, and provider utilization.
7. Evaluate BYOK when direct provider access becomes economically beneficial.

## 9. Conclusion

The capacity model provides an initial roadmap for scaling the platform from 10,000 to 1,000,000 registered users.

The estimates demonstrate the need for independently scalable services, controlled LLM usage, efficient caching, and continuous cost monitoring.

All assumptions should be reviewed after load testing and updated using actual infrastructure measurements and current OpenRouter model pricing.
