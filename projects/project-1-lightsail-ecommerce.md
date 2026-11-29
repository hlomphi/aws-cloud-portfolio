# Cloud E-commerce Infrastructure Modernisation

> **Status:** Legacy platform operated and recovered · new staging environment deployed · new production environment built, with access restricted pending public launch.

## Business problem

An e-commerce business ran a PHP and MySQL application on a single Amazon Lightsail instance. The platform needed dependable hosting, a proven recovery path and a route to an architecture that could scale and be operated with stronger security controls.

## Objective

Stabilise and protect the existing platform, then build a containerised replacement on AWS with separate staging and production environments defined as code.

## Architecture

![Cloud E-commerce Infrastructure Modernisation architecture](../diagrams/project-1-architecture.svg)

*Diagram source: [`diagrams/src/project_1.py`](../diagrams/src/project_1.py)*

| Layer | Legacy | Modernised |
| --- | --- | --- |
| Compute | Amazon Lightsail instance (PHP) | Amazon ECS on AWS Fargate |
| Data | MySQL on the instance | Amazon RDS for PostgreSQL |
| Traffic | HTTPS to the instance | HTTPS through Elastic Load Balancing in an Amazon VPC |
| Container images | — | Amazon ECR |
| Provisioning | Managed manually | Terraform |
| Security monitoring | — | Amazon GuardDuty, AWS Security Hub, AWS Config |

## Design decisions

- **Containers on Fargate rather than larger instances.** Fargate removes host patching and capacity management for a small team and lets the stateless application tier scale horizontally behind the load balancer.
- **Managed relational database.** Moving data to Amazon RDS separates state from compute, so application tasks can be replaced freely while the database gets managed backups and maintenance.
- **Infrastructure as code.** Terraform defines the new environments, so staging and production are built from the same reviewed definitions.
- **No big-bang cut-over.** The Lightsail platform stayed in service while the replacement was built and tested.

## Security

- HTTPS on both the legacy and the new platform.
- Amazon GuardDuty, AWS Security Hub and AWS Config enabled for production threat detection, posture checks and configuration history.
- Production access restricted while the platform awaits public launch.
- In the target design, application containers are reached only through the load balancer.

## Reliability and scalability

- Lightsail snapshots provide backup and restore for the legacy platform; I used them to recover the infrastructure after an instance failure.
- A backup restoration test on the new platform was completed successfully before launch.
- The application tier scales independently of the database.

## Cost optimisation

An audit of the legacy environment identified cross-Region inefficiencies. The findings shaped the replacement design and reduced *projected* monthly launch infrastructure costs. Realised savings are not claimed because the platform had not launched publicly.

## My role

I owned infrastructure delivery across both phases: legacy audit, HTTPS, DNS, backups and recovery on Lightsail, Terraform provisioning of the new platform, security service enablement and restoration testing. I also assessed integration with an external inventory system. Application development was handled separately, and an AI feature layer was outside my implementation scope.

## Implementation status

| Component | Status |
| --- | --- |
| Legacy Lightsail platform | Operated; recovered after an instance failure |
| Staging environment | Deployed |
| Production environment | Built; access restricted pending public launch |
| Backup restoration test | Completed successfully |
| Public launch | Pending at the time documented |

## Outcomes

- Legacy infrastructure recovered after an instance failure.
- Staging deployed and production infrastructure built with Terraform.
- Backup restoration verified before launch.

## Lessons learned

Prove restoration before launch, not after, and use the audit of the old platform to remove avoidable costs from the new design before they become recurring.

**AWS services:** Amazon Lightsail, Amazon ECS, AWS Fargate, Amazon ECR, Amazon VPC, Elastic Load Balancing, Amazon RDS for PostgreSQL, Amazon GuardDuty, AWS Security Hub, AWS Config. **Other:** Terraform, PHP, MySQL.
