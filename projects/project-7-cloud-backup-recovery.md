# Cloud Backup and Recovery

> **Status:** Proof of concept. Backup and restoration of files were demonstrated. Two architectural approaches were evaluated; they are alternatives, not a combined production deployment. Enterprise rollout and recovery performance are not verified.

## Business problem

An organisation needed a dependable way to back up files from laptops and workstations to AWS and restore them when needed. Network restrictions affected the file-share path.

## Objective

Evaluate practical backup and recovery approaches and prove that files can be backed up and restored.

## Evaluated architectures

![Cloud Backup and Recovery architecture](../diagrams/project-7-architecture.svg)

*Diagram source: [`diagrams/src/project_7.py`](../diagrams/src/project_7.py)*

**Option A — VPN and AWS Storage Gateway.** Devices reach an AWS Storage Gateway file share over a VPN. It suits users who expect a mapped drive, but depends on VPN and network configuration; connectivity restrictions on this path were investigated.

**Option B — browser-based backup and recovery.** Users sign in with Amazon Cognito and call Amazon API Gateway; AWS Lambda authorises each file operation and issues presigned URLs, so files move directly between the device and Amazon S3. A lifecycle policy manages retention of backup objects. Cognito authenticates users; it does not by itself authorise S3 access, and the bucket is not public.

## Design considerations

- **Network dependence.** Option A relies on the VPN path working from every user location; Option B needs only HTTPS.
- **User experience.** Option A behaves like a network drive; Option B needs a web interface.
- **Access control.** Option B authorises each object operation individually instead of relying on network position.

## Security

Both options required controlled access: network controls and VPN for Option A, and authenticated, per-operation authorisation with short-lived presigned URLs for Option B.

## Cost optimisation

Storage lifecycle and retention rules were part of the evaluation; recovery needs determine which storage classes are acceptable, given retrieval times and costs.

## My role

I assessed connectivity, storage, access control and recovery for both options, investigated the network restrictions on the file-share path and evaluated secure upload and recovery flows for the browser-based alternative.

## Implementation status

| Component | Status |
| --- | --- |
| Proof of concept: file backup and restoration | Demonstrated |
| Option A (VPN + Storage Gateway) | Evaluated; connectivity constraints identified |
| Option B (browser-based) | Evaluated and documented |
| Enterprise rollout | Not verified |

## Lessons learned

Test connectivity and restoration from real user devices before choosing a backup approach.

**AWS services (evaluated):** AWS Storage Gateway, Amazon S3, Amazon Cognito, Amazon API Gateway, AWS Lambda.
