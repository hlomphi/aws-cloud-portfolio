"""Project 5 — Generative AI SaaS infrastructure."""
from awsdiagram import Diagram


def build(icons):
    d = Diagram(icons, 1280, 820,
                "Generative AI SaaS Infrastructure",
                "Terraform-managed ECS Fargate platform with keyless GitHub Actions deployment (OIDC) and Amazon Bedrock inference",
                "implemented", "Staging and production established",
                "Users resolve the application through Cloudflare DNS and reach an unspecified application ingress in front of "
                "Amazon ECS on AWS Fargate. ECS tasks use Amazon RDS for PostgreSQL, Amazon ElastiCache for Redis and Amazon "
                "SQS with a dead-letter queue, and call Amazon Bedrock (Claude Haiku 4.5) for agent inference. GitHub Actions "
                "authenticates through an IAM OIDC provider to obtain temporary credentials for Terraform and deployments, and "
                "pushes container images to Amazon ECR. Staging and production are separate deployments of the same pattern.")

    d.group("cloud", 290, 120, 960, 650, "AWS Cloud")
    d.group("region", 310, 160, 920, 590, "AWS Region")
    # Two stacked frames indicate separate staging and production deployments.
    d.group("generic", 504, 186, 520, 520, "")
    d.group("generic", 490, 200, 520, 520, "Application environment ×2 — staging · production", fill="#FFFFFF")

    d.node("users", 130, 260, ["Users"])
    d.box(130, 390, 190, 52, ["Cloudflare DNS", "external DNS provider"])
    d.box(130, 560, 200, 60, ["GitHub Actions", "Terraform + deploy workflows"])

    d.box(590, 260, 170, 52, ["Application ingress", "type not specified"], dashed=True)
    d.node("ecs", 590, 430, ["Amazon ECS on", "AWS Fargate"])
    d.node("rds", 800, 300, ["Amazon RDS", "for PostgreSQL"])
    d.node("elasticache", 930, 300, ["ElastiCache", "for Redis"])
    d.node("sqs", 800, 560, ["Amazon SQS", "work queue"])
    d.node("sqs", 930, 560, ["Amazon SQS", "dead-letter queue"])
    d.node("bedrock", 1120, 430, ["Amazon Bedrock", "Claude Haiku 4.5"])
    d.node("iam", 400, 560, ["AWS IAM", "OIDC provider + role"])
    d.node("ecr", 400, 690, ["Amazon ECR", "images"])

    d.edge([(154, 260), (505, 260)], "HTTPS", at=(230, 260))
    d.edge([(130, 300), (130, 364)], "DNS lookup", dashed=True, at=(130, 332))
    d.edge([(590, 286), (590, 406)])
    d.edge([(614, 430), (700, 430), (700, 300), (776, 300)], "SQL", at=(740, 300))
    d.edge([(700, 300), (700, 240), (930, 240), (930, 276)], "cache", at=(860, 240))
    d.edge([(700, 430), (700, 560), (776, 560)], "enqueue", at=(740, 560))
    d.edge([(824, 560), (906, 560)], "failed\nmessages", at=(865, 532))
    d.edge([(800, 604), (800, 650), (590, 650), (590, 486)], "consume work items", at=(700, 650))
    d.edge([(614, 430), (1096, 430)], "model inference", at=(990, 430))
    d.edge([(230, 560), (376, 560)], "OIDC token →\ntemporary credentials", at=(303, 525))
    d.edge([(424, 560), (490, 560)], "deploy", dashed=True, at=(457, 590))
    d.edge([(130, 590), (130, 690), (376, 690)], "push image", at=(250, 690))
    d.edge([(424, 690), (530, 690), (530, 440), (566, 440)], "image pull", at=(530, 600))
    return d
