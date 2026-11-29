"""Project 2 — Serverless media archive platform."""
from awsdiagram import Diagram


def build(icons):
    d = Diagram(icons, 1280, 720,
                "Serverless Media Archive Platform",
                "Direct browser-to-S3 multipart uploads coordinated by API Gateway and Lambda; archival via native S3 Lifecycle",
                "implemented", "Implemented · used operationally",
                "Uploaders and administrators sign in with Amazon Cognito and call Amazon API Gateway, which invokes AWS Lambda "
                "to authorise and coordinate multipart uploads and return short-lived presigned URLs. The browser transfers "
                "media parts directly to Amazon S3; media bytes do not pass through API Gateway or Lambda. S3 Lifecycle rules "
                "transition eligible objects to archival storage classes. AWS KMS, IAM and Amazon CloudWatch provide "
                "encryption, least-privilege access and operational visibility.")

    d.group("cloud", 180, 120, 1070, 520, "AWS Cloud")
    d.group("region", 200, 160, 1030, 460, "AWS Region")
    d.group("generic", 990, 200, 220, 400, "Security and operations")

    d.node("client", 90, 380, ["Web browser", "uploaders and", "administrators"])

    d.node("cognito", 380, 260, ["Amazon Cognito", "user pool · role groups"])
    d.node("apigw", 610, 260, ["Amazon API Gateway", "Cognito authoriser"])
    d.node("lambda", 840, 260, ["AWS Lambda", "upload coordination"])
    d.node("s3", 610, 520, ["Amazon S3", "encrypted media bucket"])
    d.node("glacier", 840, 520, ["S3 archival", "storage classes"])

    d.node("iam", 1100, 270, ["AWS IAM", "least-privilege roles"])
    d.node("kms", 1100, 390, ["AWS KMS", "encryption keys"])
    d.node("cloudwatch", 1100, 510, ["Amazon CloudWatch", "logs and metrics"])

    d.edge([(90, 352), (90, 260), (354, 260)], "① sign-in", at=(230, 260))
    d.edge([(116, 395), (610, 395), (610, 318)], "② authenticated API request (JWT)", at=(400, 395))
    d.edge([(406, 260), (584, 260)], "token validation", dashed=True, at=(495, 246), both=False)
    d.edge([(636, 260), (814, 260)], "③ initiate · sign parts\n· complete", at=(725, 232))
    d.edge([(840, 318), (840, 450), (680, 450), (680, 494)], "multipart upload API calls", at=(770, 450))
    d.edge([(90, 440), (90, 520), (584, 520)], "④ direct multipart upload\n(short-lived presigned URLs)", at=(330, 520))
    d.edge([(636, 520), (814, 520)], "S3 Lifecycle\ntransition", at=(725, 548))
    return d
