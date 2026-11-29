"""Project 4 — AI-powered document intelligence platform."""
from awsdiagram import Diagram


def build(icons):
    d = Diagram(icons, 1280, 800,
                "AI-Powered Document Intelligence Platform",
                "Queue-driven ingestion, AI extraction, deterministic validation and human exception review (synthetic / test data only)",
                "partial", "Handed over · validation and legal review pending",
                "Test users sign in with Amazon Cognito and submit documents to Amazon S3 (the ingestion authorisation mechanism "
                "is not shown). S3 event notifications queue work in Amazon SQS for AWS Lambda and Amazon ECS on AWS Fargate "
                "workers, which send born-digital and scanned documents to extraction services in a second AWS Region: Amazon "
                "Bedrock, Amazon Textract and Amazon Bedrock Data Automation. Extracted data passes deterministic validation; "
                "exceptions go to human review and results are stored in Amazon Aurora PostgreSQL through the RDS Data API. "
                "Cross-Region processing and de-identification were subject to a pending legal review.")

    d.group("cloud", 170, 120, 1080, 610, "AWS Cloud")
    d.group("region", 190, 160, 1040, 310, "Primary AWS Region — application and storage")
    d.group("generic", 600, 300, 260, 150, "Processing workers")
    d.group("region", 190, 500, 1040, 210, "Second AWS Region — AI processing (subject to pending legal review)")
    d.group("generic", 440, 540, 600, 150, "Extraction services")

    d.node("users", 80, 320, ["Test users", "reviewers"])

    d.node("cognito", 310, 250, ["Amazon Cognito", "sign-in with MFA"])
    d.node("s3", 310, 390, ["Amazon S3", "test documents"])
    d.node("sqs", 480, 390, ["Amazon SQS", "work queue"])
    d.node("lambda", 670, 365, ["AWS Lambda"])
    d.node("ecs", 790, 365, ["Amazon ECS", "on AWS Fargate"])
    d.node("gear", 980, 390, ["Deterministic", "validation"])
    d.node("authuser", 980, 235, ["Human exception", "review"])
    d.node("aurora", 1140, 390, ["Aurora PostgreSQL", "via RDS Data API"])

    d.node("bedrock", 560, 610, ["Amazon Bedrock", "born-digital extraction"])
    d.node("bedrock", 740, 610, ["Bedrock Data", "Automation"])
    d.node("textract", 920, 610, ["Amazon Textract", "scanned documents"])

    d.edge([(80, 294), (80, 250), (284, 250)], "sign-in", at=(180, 250))
    d.edge([(80, 382), (80, 390), (284, 390)], "document upload\n(authorisation not shown)", at=(180, 418))
    d.edge([(336, 390), (454, 390)], "S3 event", at=(395, 376))
    d.edge([(506, 390), (600, 390)])
    d.edge([(730, 450), (730, 540)], "born-digital and\nscanned documents", at=(730, 492))
    d.edge([(980, 540), (980, 448)], "extracted data", at=(980, 486))
    d.edge([(1006, 390), (1114, 390)], "validated result", at=(1060, 376))
    d.edge([(980, 364), (980, 296)], "exception", at=(980, 330))
    d.edge([(1006, 235), (1140, 235), (1140, 364)], "resolution", at=(1075, 235))
    return d
