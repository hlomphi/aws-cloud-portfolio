"""Project 6 — Cloud contact centre (proposed)."""
from awsdiagram import Diagram


def build(icons):
    d = Diagram(icons, 1280, 700,
                "Cloud Contact Centre Architecture",
                "Pre-sales proposal: Lex IVR, Lambda lead screening, priority-based routing and voicemail transcription",
                "proposed", "Proposed · not deployed",
                "Proposed design only. Callers reach Amazon Connect, where an Amazon Lex IVR captures intent. AWS Lambda "
                "screens and qualifies leads using Amazon DynamoDB records and feeds priority-based, sequential agent routing. "
                "Unanswered calls are recorded as voicemail in Amazon S3 and transcribed with Amazon Transcribe. CRM integration "
                "was proposed. Regional availability, telephony support and number porting required validation.")

    d.group("cloud", 170, 120, 860, 500, "AWS Cloud")
    d.group("proposed", 190, 160, 820, 440, "AWS Region — proposed (service availability, telephony and porting to validate)")

    d.node("mobile", 80, 330, ["Caller", "telephone"])
    d.node("connect", 300, 330, ["Amazon Connect", "contact flow"])
    d.node("lex", 460, 330, ["Amazon Lex", "IVR"])
    d.node("lambda", 625, 330, ["AWS Lambda", "screening and", "qualification"])
    d.node("connect", 815, 330, ["Priority routing", "queues · sequential offer"])
    d.node("dynamodb", 625, 510, ["Amazon DynamoDB", "lead and routing records"])
    d.node("s3", 815, 510, ["Amazon S3", "voicemail recordings"])
    d.node("transcribe", 960, 510, ["Amazon", "Transcribe"])

    d.node("users", 1150, 330, ["Agents", "contact control panel"])
    d.box(1150, 200, 170, 52, ["CRM", "integration proposed"], dashed=True)

    d.edge([(104, 330), (276, 330)], "inbound call", at=(190, 330))
    d.edge([(324, 330), (436, 330)], "intent", at=(380, 316))
    d.edge([(484, 330), (601, 330)], "lead details", at=(542, 316))
    d.edge([(649, 330), (791, 330)], "priority", at=(720, 316))
    d.edge([(625, 404), (625, 486)], "lookup", both=True, at=(625, 445))
    d.edge([(839, 330), (1126, 330)], "offer call to next available agent", at=(985, 316))
    d.edge([(815, 388), (815, 486)], "unanswered →\nvoicemail", at=(815, 437))
    d.edge([(839, 510), (936, 510)])
    d.edge([(625, 306), (625, 200), (1065, 200)], "proposed integration", dashed=True, at=(850, 200))
    return d
