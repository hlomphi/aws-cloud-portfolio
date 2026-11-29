# Cloud Migration and Disaster Recovery

> **Status:** Workload and data migration to AWS completed. The high-availability and disaster recovery architecture is a documented design; deployment of its individual components was not verified and is not claimed.

## Business problem

A business ran several application workloads and a terabyte-scale data estate in an existing environment. It needed to move them to AWS and to understand how they would be kept available and recovered after a failure.

## Objective

Migrate the virtual-machine workloads and data to AWS, and define a target architecture with clear recovery objectives.

## Architecture

![Cloud Migration and Disaster Recovery architecture](../diagrams/project-3-architecture.svg)

*Diagram source: [`diagrams/src/project_3.py`](../diagrams/src/project_3.py). The diagram is a logical target design, not an as-built inventory.*

- **Connectivity:** AWS Site-to-Site VPN between the existing environment and an Amazon VPC.
- **Compute:** Amazon EC2 workloads in private subnets across two Availability Zones.
- **Database:** Amazon RDS Multi-AZ with a synchronous standby.
- **Backup:** AWS Backup plans and vault in the primary Region.
- **Recovery:** cross-Region copies of backups (planned).

## Design decisions

- **Rehost first.** Moving virtual machines largely as they were lowered migration risk; optimisation could follow once workloads were stable in AWS.
- **Private subnets for workloads.** Application servers sit in private subnets, with access controlled at the network boundary.
- **Multi-AZ for availability, cross-Region copies for disaster recovery.** Multi-AZ protects against a facility failure; Region-level events need separate backup copies elsewhere.
- **Recovery objectives first.** Recovery time and recovery point objectives guided the backup schedule and recovery design rather than the other way round.

## Security

Controlled connectivity over an encrypted VPN, workloads in private subnets, and access controls and network boundaries around compute and storage.

## Reliability and scalability

The design spreads compute and database across two Availability Zones and keeps backups in a separate Region. Recovery objectives were set during planning; recovery and failover were not measured, so no results are claimed.

## Cost optimisation

The design considered sizing workloads to demand and using storage lifecycle and backup retention policies to control long-term storage cost.

## My role

I led the engagement: discovery, workload and dependency assessment, cloud architecture, migration planning and sequencing, and delivery of the migration.

## Implementation status

| Component | Status |
| --- | --- |
| Migration of multiple virtual machines and terabyte-scale data | Completed |
| VPC, Multi-AZ placement, Amazon RDS Multi-AZ, Site-to-Site VPN | Documented design; deployment not individually verified |
| AWS Backup configuration | Documented design; not verified |
| Cross-Region recovery copies | Planned |
| Failover and recovery testing | Not performed or not recorded |

## Outcomes

Workloads and terabyte-scale data were migrated to AWS successfully, and a high-availability and disaster recovery design was documented with recovery objectives.

## Lessons learned

Record recovery objectives separately from test results, and verify what was deployed component by component before reporting it.

**AWS services (design):** Amazon VPC, Amazon EC2, Amazon RDS, AWS Site-to-Site VPN, AWS Backup.
