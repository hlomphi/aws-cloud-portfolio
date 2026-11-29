"""Project 7 — Cloud backup and recovery (evaluated options)."""
from awsdiagram import Diagram


def build(icons):
    d = Diagram(icons, 1280, 780,
                "Cloud Backup and Recovery",
                "Two evaluated approaches for laptop and workstation backup; not a combined production architecture",
                "poc", "Proof of concept · options evaluated",
                "Option A connects devices over VPN to an AWS Storage Gateway file share; connectivity restrictions on this path "
                "were investigated. Option B is a browser-based alternative: users sign in with Amazon Cognito, call Amazon API "
                "Gateway and AWS Lambda to authorise individual file operations, and upload or recover files directly to and "
                "from Amazon S3 with presigned URLs, with a lifecycle policy on backup objects. The proof of concept "
                "demonstrated backup and restoration; enterprise rollout is not verified.")

    d.group("generic", 200, 120, 1030, 210, "Option A — evaluated: VPN and AWS Storage Gateway file share")
    d.group("generic", 200, 380, 1030, 320, "Option B — evaluated: browser-based backup and recovery on AWS")

    d.node("client", 90, 380, ["Laptop or", "workstation"])

    d.box(430, 225, 210, 56, ["VPN connectivity", "restrictions investigated"])
    d.node("storagegateway", 760, 225, ["AWS Storage Gateway", "file share"])

    d.node("cognito", 330, 480, ["Amazon Cognito", "sign-in"])
    d.node("apigw", 560, 480, ["Amazon API Gateway"])
    d.node("lambda", 790, 480, ["AWS Lambda", "authorise file operations"])
    d.node("s3", 790, 620, ["Amazon S3", "backup objects · lifecycle policy"])

    d.edge([(90, 354), (90, 225), (325, 225)], "file access", both=True, at=(200, 225))
    d.edge([(535, 225), (736, 225)], "file-share path", both=True, at=(635, 211))
    d.edge([(116, 370), (250, 370), (250, 480), (306, 480)], "sign-in", at=(250, 430))
    d.edge([(116, 355), (560, 355), (560, 456)], "authenticated request", at=(400, 355))
    d.edge([(584, 480), (766, 480)], "invoke", at=(675, 466))
    d.edge([(790, 534), (790, 596)], "presigned URLs", at=(860, 565))
    d.edge([(90, 442), (90, 620), (766, 620)], "upload and recovery (direct to S3, presigned)", both=True, at=(400, 620))
    return d
