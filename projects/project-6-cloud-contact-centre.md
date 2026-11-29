# Cloud Contact Centre Architecture

> **Status:** Proposed architecture from a pre-sales engagement. The opportunity closed before delivery; no infrastructure was deployed.

## Business problem

A sales-led contact centre needed to qualify incoming callers, prioritise valuable leads, reach the next available agent quickly and capture voicemail for calls nobody answered.

## Objective

Design a cloud contact centre on AWS with automated screening, priority-based routing and transcribed voicemail, delivered in phases.

## Proposed architecture

![Cloud Contact Centre Architecture](../diagrams/project-6-architecture.svg)

*Diagram source: [`diagrams/src/project_6.py`](../diagrams/src/project_6.py)*

1. Calls arrive at **Amazon Connect**.
2. An **Amazon Lex** IVR captures the caller's intent and details.
3. **AWS Lambda** screens and qualifies the lead using records in **Amazon DynamoDB**.
4. Priority rules order the queue and offer the call to agents in sequence.
5. Unanswered calls go to voicemail; recordings are stored in **Amazon S3** and transcribed with **Amazon Transcribe**.
6. CRM integration was proposed.

## Design decisions

- **Managed contact centre service** rather than self-hosted telephony, so capacity follows call volume with no hardware.
- **Screening in Lambda** keeps business rules in code that can be tested and changed without editing contact flows.
- **DynamoDB** for low-latency lookups during a live call.
- **Phased delivery** to limit delivery risk; the plan sequenced the work into stages.

## Security and governance

Voicemail recordings and transcripts contain personal information, so access and retention controls on S3 were part of the design. Regional service availability, telephony support and number porting needed validation before delivery.

## Reliability and scalability

All components are managed, regional services that scale with call volume.

## Cost optimisation

An AWS cost model supported the phased delivery plan. Pricing would need to be revalidated before any procurement.

## My role

I carried out technical discovery and produced the architecture, the AWS cost model and the phased delivery plan.

## Implementation status

| Component | Status |
| --- | --- |
| Architecture, cost model and delivery plan | Produced |
| Infrastructure | Not deployed |

## Lessons learned

Validate telephony prerequisites (Regional availability, number porting) before committing to a routing design and schedule.

**AWS services (proposed):** Amazon Connect, Amazon Lex, AWS Lambda, Amazon DynamoDB, Amazon S3, Amazon Transcribe.
