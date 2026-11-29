"""Project 3 — Cloud migration and disaster recovery."""
from awsdiagram import Diagram


def build(icons):
    d = Diagram(icons, 1280, 830,
                "Cloud Migration and Disaster Recovery",
                "Completed: workload and data migration · Target design: Multi-AZ placement, Amazon RDS, AWS Backup and cross-Region recovery",
                "partial", "Migration completed · DR design documented",
                "Existing virtual-machine workloads and data were migrated to AWS. The documented target design connects the "
                "existing environment over AWS Site-to-Site VPN to an Amazon VPC with Amazon EC2 workloads in private subnets "
                "across two Availability Zones and an Amazon RDS Multi-AZ deployment. AWS Backup protects workloads, with "
                "cross-Region backup copies planned for recovery. Deployment of individual design components is not verified.")

    d.group("dc", 30, 200, 230, 400, "Existing environment")
    d.group("cloud", 290, 120, 960, 640, "AWS Cloud")
    d.group("region", 310, 160, 700, 580, "Primary AWS Region")
    d.group("vpc", 450, 200, 540, 400, "Amazon VPC — target design")
    d.group("az", 470, 240, 245, 350, "Availability Zone A")
    d.group("az", 725, 240, 245, 350, "Availability Zone B")
    d.group("private", 485, 270, 215, 305, "Private subnet")
    d.group("private", 740, 270, 215, 305, "Private subnet")
    d.group("generic", 1030, 160, 200, 580, "Recovery Region — planned")

    d.node("servers", 145, 300, ["Virtual machines", "application workloads"])
    d.node("folders", 145, 470, ["File and", "application data"])

    d.node("vpn", 380, 360, ["Site-to-Site", "VPN"])
    d.node("ec2", 592, 360, ["Amazon EC2", "workloads"])
    d.node("ec2", 847, 360, ["Amazon EC2", "workloads"])
    d.node("rds", 592, 490, ["Amazon RDS", "primary"])
    d.node("rds", 847, 490, ["Amazon RDS", "standby"])
    d.node("backup", 720, 660, ["AWS Backup", "backup plans and vault"])
    d.node("backup", 1130, 660, ["Backup copies", "planned"], dashed=True)

    d.edge([(260, 360), (356, 360)], "workload and\ndata migration", at=(305, 325))
    d.edge([(404, 360), (568, 360)])
    d.edge([(592, 418), (592, 466)], "SQL", at=(570, 442))
    d.edge([(616, 490), (823, 490)], "synchronous replication", dashed=True, at=(720, 476))
    d.edge([(720, 600), (720, 634)], "backup", at=(760, 617))
    d.edge([(746, 660), (1104, 660)], "cross-Region copy (planned)", dashed=True, at=(920, 660))
    return d
