"""Project 1 — Cloud e-commerce infrastructure modernisation."""
from awsdiagram import Diagram


def build(icons):
    d = Diagram(icons, 1280, 790,
                "Cloud E-commerce Infrastructure Modernisation",
                "Legacy PHP/MySQL hosting on Amazon Lightsail and the containerised replacement platform on Amazon ECS",
                "partial", "Staging deployed · production built, access restricted",
                "Customers reach a legacy PHP and MySQL application on Amazon Lightsail with snapshot backup and restore. "
                "The modernised platform, provisioned with Terraform, routes HTTPS traffic through Elastic Load Balancing in "
                "an Amazon VPC to Amazon ECS on AWS Fargate, which pulls images from Amazon ECR and uses Amazon RDS for "
                "PostgreSQL. GuardDuty, Security Hub and AWS Config provide security and compliance monitoring. Staging is "
                "deployed; production is built with access restricted pending public launch.")

    d.group("cloud", 30, 180, 1220, 530, "AWS Cloud")
    d.group("generic", 60, 230, 380, 450, "Legacy hosting")
    d.group("region", 470, 230, 750, 450, "AWS Region — modernised platform")
    d.group("vpc", 650, 290, 540, 180, "Amazon VPC")
    d.group("generic", 650, 510, 540, 150, "Security and compliance monitoring")

    d.node("users", 640, 116, ["Customers", "web browsers"])
    d.box(1080, 116, 220, 52, ["Terraform", "infrastructure as code"])

    d.node("lightsail", 350, 360, ["Amazon Lightsail", "PHP application + MySQL"])
    d.node("disk", 350, 560, ["Lightsail snapshots", "backup and restore"])

    d.node("elb", 790, 375, ["Elastic Load Balancing", "HTTPS listener"])
    d.node("ecs", 960, 375, ["Amazon ECS", "on AWS Fargate"])
    d.node("rds", 1120, 375, ["Amazon RDS", "for PostgreSQL"])
    d.node("ecr", 545, 375, ["Amazon ECR", "container images"])

    d.node("guardduty", 760, 580, ["Amazon GuardDuty"])
    d.node("securityhub", 920, 580, ["AWS Security Hub"])
    d.node("config", 1080, 580, ["AWS Config"])

    # Legacy path
    d.edge([(616, 116), (350, 116), (350, 334)], "HTTPS (legacy)", at=(470, 116))
    d.edge([(350, 424), (350, 534)], "snapshot / restore", both=True, at=(350, 478))
    # Modernised path
    d.edge([(664, 116), (790, 116), (790, 349)], "HTTPS\n(production restricted\npending launch)", at=(790, 200))
    d.edge([(814, 375), (934, 375)])
    d.edge([(984, 375), (1094, 375)], "SQL", at=(1040, 362))
    d.edge([(545, 438), (545, 488), (960, 488), (960, 438)], "image pull", at=(700, 488))
    d.edge([(1080, 142), (1080, 230)], "provisions", dashed=True, at=(1080, 160))
    return d
