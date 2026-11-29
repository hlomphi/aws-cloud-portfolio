# Generative AI SaaS Infrastructure

> **Status:** Staging and production environments established. PostgreSQL database and AI agent migrations completed. Realised cost savings are not claimed.

## Business problem

An AI-powered SaaS platform had outgrown its original hosting. It needed repeatable staging and production infrastructure, a managed database, secure automated deployments and a way to compare AI model providers.

## Objective

Move the platform onto Terraform-managed AWS infrastructure with keyless CI/CD, managed data services and AI inference through Amazon Bedrock.

## Architecture

![Generative AI SaaS Infrastructure architecture](../diagrams/project-5-architecture.svg)

*Diagram source: [`diagrams/src/project_5.py`](../diagrams/src/project_5.py). Logical service view; not a network or security-group configuration.*

- **Runtime:** Amazon ECS on AWS Fargate for application and worker tasks.
- **Data:** Amazon RDS for PostgreSQL and Amazon ElastiCache for Redis.
- **Asynchronous work:** Amazon SQS with a dead-letter queue for messages that repeatedly fail.
- **AI:** Amazon Bedrock with a Claude Haiku 4.5 model for the platform's AI agent.
- **Delivery:** GitHub Actions and Terraform; container images in Amazon ECR.
- **DNS:** Cloudflare. DNS resolves the application name; it is not part of the request path.
- **Ingress:** the application entry point is intentionally not specified; ECS tasks are not shown as directly internet-exposed.
- **Environments:** staging and production are separate deployments of the same pattern.

## Design decisions

- **GitHub Actions OIDC instead of stored keys.** Workflows exchange a short-lived OIDC token for temporary credentials by assuming a scoped IAM role, so no long-lived AWS access keys are stored in GitHub. Terraform and the deployment tooling make changes using those credentials.
- **Dead-letter queue.** Poison messages are isolated after a set number of receives instead of blocking the queue.
- **Managed inference.** Moving the agent to Bedrock keeps inference inside AWS and lets models be compared without new infrastructure.
- **Terraform for both environments** so staging is a faithful rehearsal of production.

## Security

- Keyless CI/CD through IAM OIDC federation and a least-privilege deployment role.
- AWS Well-Architected and infrastructure security reviews.
- External or global AI inference can involve cross-border data processing, which has to be considered when choosing providers and inference profiles.

## Reliability and scalability

Fargate services scale tasks independently; SQS decouples request handling from background work; Redis provides an in-memory cache; managed PostgreSQL provides automated backups.

## Cost optimisation

Prompt caching and an AI provider comparison were used to manage inference costs. Realised savings were not measured and are not claimed.

## My role

I led infrastructure design, the database and AI agent migrations, monitoring and technical review. Application development was handled separately.

## Implementation status

| Component | Status |
| --- | --- |
| Staging and production environments | Established |
| PostgreSQL migration to Amazon RDS | Completed |
| AI agent moved to Amazon Bedrock | Completed |
| Well-Architected and security reviews | Completed |

## Lessons learned

Track hosting, database and inference boundaries separately when planning a migration; each moves on its own timeline.

**AWS services:** Amazon ECS, AWS Fargate, Amazon ECR, Amazon RDS for PostgreSQL, Amazon ElastiCache for Redis, Amazon SQS, Amazon Bedrock, AWS IAM (OIDC). **Other:** Terraform, GitHub Actions, Cloudflare DNS.
