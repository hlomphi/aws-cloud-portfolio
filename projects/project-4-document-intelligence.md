# AI-Powered Document Intelligence Platform

> **Status:** Handed over. Final end-to-end validation and a legal review (including cross-Region processing and de-identification) were pending at handover. Use was limited to synthetic or test data. Not presented as a validated production system.

## Business problem

An organisation needed to extract structured data from a mix of born-digital and scanned documents, check it reliably, and route uncertain results to people for review.

## Objective

Build a secure, queue-driven processing pipeline combining AI extraction with deterministic validation and human exception handling.

## Architecture

![AI-Powered Document Intelligence Platform architecture](../diagrams/project-4-architecture.svg)

*Diagram source: [`diagrams/src/project_4.py`](../diagrams/src/project_4.py)*

1. Users authenticate with **Amazon Cognito** (MFA). Authentication alone does not grant S3 access; the ingestion authorisation mechanism is not shown.
2. Documents land in **Amazon S3**; event notifications place work on **Amazon SQS**.
3. **AWS Lambda** and **Amazon ECS on AWS Fargate** workers take work from the queue.
4. Separate extraction paths handle born-digital and scanned documents using **Amazon Bedrock**, **Amazon Bedrock Data Automation** and **Amazon Textract**, hosted in a second AWS Region.
5. **Deterministic validation** checks the extracted data. Passing results are stored in **Amazon Aurora Serverless v2 (PostgreSQL)** through the RDS Data API; exceptions go to **human review**.

## Design decisions

- **Queue between ingestion and processing** so bursts are absorbed and failed items can be retried without losing documents.
- **Lambda plus Fargate** so short tasks run serverlessly while longer or heavier processing runs in containers without Lambda's time limit.
- **Deterministic checks after AI extraction.** Model output is validated against rules before it is trusted, and anything uncertain goes to a person.
- **Aurora Serverless v2 with the Data API** so capacity follows load and functions can query without managing connection pools.

## Security and compliance

- Cognito authentication with MFA.
- Infrastructure defined in AWS CloudFormation and checked with cfn-guard policy rules.
- Application and storage in one Region, AI processing in another. Cross-border processing and de-identification controls were part of the pending legal review, which is why only synthetic or test data was used.

## Reliability and scalability

Queue-based decoupling, managed scaling for Lambda, Fargate and Aurora Serverless v2, and isolated failure handling through the exception path.

## Cost optimisation

Over several architecture iterations, removing VPC endpoints that were not needed reduced *estimated* recurring costs. Serverless and on-demand services keep idle cost low.

## My role

I led the cloud architecture, the security and compliance assessment, and the cost analysis across multiple architecture iterations.

## Implementation status

| Component | Status |
| --- | --- |
| Platform build and handover | Completed |
| End-to-end validation | Pending at handover |
| Legal review (cross-Region processing, de-identification) | Pending at handover |
| Production use with real documents | Not claimed |

## Lessons learned

Keep extraction, deterministic validation and exception review as separate steps so each can be tested and improved on its own, and settle data-residency questions before choosing Regions for AI processing.

**AWS services:** Amazon S3, Amazon SQS, AWS Lambda, Amazon ECS, AWS Fargate, Amazon Bedrock, Amazon Bedrock Data Automation, Amazon Textract, Amazon Aurora Serverless v2 (PostgreSQL), RDS Data API, Amazon Cognito, AWS CloudFormation. **Other:** cfn-guard.
