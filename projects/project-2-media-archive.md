# Serverless Media Archive Platform

> **Status:** Implemented and used operationally by a media production team. Historical usage only; this does not describe current capacity.

## Business problem

A media production organisation generated very large video files that had to be uploaded reliably over ordinary internet connections, retained long term at low cost and managed by people with different permissions (uploaders and administrators).

## Objective

Provide a secure web-based archive that accepts very large files without routing them through application servers, and moves ageing content to archival storage automatically.

## Architecture

![Serverless Media Archive Platform architecture](../diagrams/project-2-architecture.svg)

*Diagram source: [`diagrams/src/project_2.py`](../diagrams/src/project_2.py)*

1. Users sign in with **Amazon Cognito**; group membership distinguishes uploaders from administrators.
2. The browser calls **Amazon API Gateway** with its token; a Cognito authoriser validates it.
3. **AWS Lambda** authorises the request and coordinates the multipart upload: it initiates the upload, issues short-lived presigned URLs for each part and completes the upload.
4. The browser sends the parts **directly to Amazon S3**. Media bytes never pass through API Gateway or Lambda.
5. **S3 Lifecycle** rules transition eligible objects to archival storage classes.

## Design decisions

- **Direct-to-S3 multipart transfer.** API Gateway and Lambda have request payload limits measured in megabytes, so proxying multi-gigabyte media through them is impractical. Presigned multipart uploads keep the control plane (authorisation, coordination) separate from the data plane (bytes to S3).
- **Part-level recovery.** Parts upload in parallel and can be retried individually, so an interrupted transfer does not restart from zero.
- **Native S3 Lifecycle instead of custom code.** Archival transitions are declarative bucket rules; no scheduler or event pipeline is needed for ordinary tiering.
- **Serverless control plane.** Lambda and API Gateway are billed per request and need no server maintenance, which suits intermittent upload activity.

## Security

- Authentication through Cognito; role groups scope which file operations each user can perform.
- Presigned URLs are short-lived and scoped to a single object and part.
- Lambda runs with a least-privilege IAM role; the bucket is not public.
- Server-side encryption of stored media with AWS KMS keys.
- Amazon CloudWatch logs and metrics for the API and Lambda functions.

## Reliability and scalability

S3 and Lambda scale with demand without capacity planning. Upload reliability comes from multipart transfer with per-part retries rather than a single long-running request.

## Cost optimisation

Storage is the dominant cost, so archival storage classes handle content that is rarely accessed. Tier selection has to account for minimum storage durations, request charges and retrieval fees as well as storage price.

## My role

I owned the solution architecture (ingestion, access control and storage lifecycle) and contributed to implementation as part of the delivery team.

## Implementation status

| Component | Status |
| --- | --- |
| Web archive, authentication and upload coordination | Implemented and used operationally |
| Direct multipart uploads to S3 | Implemented |
| Lifecycle archival | Implemented with S3 Lifecycle rules |

## Outcomes

The archive was implemented and used by the media production team and supported multi-terabyte storage during the engagement. Measured transfer performance and realised savings were not recorded, so they are not claimed.

## Lessons learned

Separate upload coordination from file transfer, and design recovery at the part level when files are large and connections are unreliable.

**AWS services:** Amazon S3, S3 Lifecycle and archival storage classes, Amazon API Gateway, AWS Lambda, Amazon Cognito, AWS IAM, AWS KMS, Amazon CloudWatch.
