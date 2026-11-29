"""Minimal, dependency-free SVG builder for AWS architecture diagrams.

Icons are taken unmodified from the official AWS Architecture Icons asset
package (https://aws.amazon.com/architecture/icons/) and embedded once per
diagram as <symbol> definitions, so the exported SVG is self-contained and
renders on GitHub without external references.

Layouts are explicit (coordinates are set in each project spec) so that
labels never overlap and the output is fully reproducible.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

FONT = "Arial, Helvetica, sans-serif"
INK = "#232F3E"
MUTED = "#545B64"
EDGE = "#545B64"

# Official AWS icon file names (searched recursively in the asset package).
ICONS = {
    # Service icons (48 px set)
    "apigw": "Arch_Amazon-API-Gateway_48.svg",
    "aurora": "Arch_Amazon-Aurora_48.svg",
    "backup": "Arch_AWS-Backup_48.svg",
    "bedrock": "Arch_Amazon-Bedrock_48.svg",
    "cloudwatch": "Arch_Amazon-CloudWatch_48.svg",
    "cognito": "Arch_Amazon-Cognito_48.svg",
    "config": "Arch_AWS-Config_48.svg",
    "connect": "Arch_Amazon-Connect_48.svg",
    "dynamodb": "Arch_Amazon-DynamoDB_48.svg",
    "ec2": "Arch_Amazon-EC2_48.svg",
    "ecr": "Arch_Amazon-Elastic-Container-Registry_48.svg",
    "ecs": "Arch_Amazon-Elastic-Container-Service_48.svg",
    "elasticache": "Arch_Amazon-ElastiCache_48.svg",
    "elb": "Arch_Elastic-Load-Balancing_48.svg",
    "fargate": "Arch_AWS-Fargate_48.svg",
    "glacier": "Arch_Amazon-Simple-Storage-Service-Glacier_48.svg",
    "guardduty": "Arch_Amazon-GuardDuty_48.svg",
    "iam": "Arch_AWS-Identity-and-Access-Management_48.svg",
    "kms": "Arch_AWS-Key-Management-Service_48.svg",
    "lambda": "Arch_AWS-Lambda_48.svg",
    "lex": "Arch_Amazon-Lex_48.svg",
    "lightsail": "Arch_Amazon-Lightsail_48.svg",
    "rds": "Arch_Amazon-RDS_48.svg",
    "s3": "Arch_Amazon-Simple-Storage-Service_48.svg",
    "securityhub": "Arch_AWS-Security-Hub_48.svg",
    "sqs": "Arch_Amazon-Simple-Queue-Service_48.svg",
    "storagegateway": "Arch_AWS-Storage-Gateway_48.svg",
    "textract": "Arch_Amazon-Textract_48.svg",
    "transcribe": "Arch_Amazon-Transcribe_48.svg",
    "vpn": "Arch_AWS-Site-to-Site-VPN_48.svg",
    # General resource icons (light theme)
    "users": "Res_Users_48_Light.svg",
    "user": "Res_User_48_Light.svg",
    "authuser": "Res_Authenticated-User_48_Light.svg",
    "client": "Res_Client_48_Light.svg",
    "servers": "Res_Servers_48_Light.svg",
    "folders": "Res_Folders_48_Light.svg",
    "gear": "Res_Gear_48_Light.svg",
    "disk": "Res_Disk_48_Light.svg",
    "documents": "Res_Documents_48_Light.svg",
    "mobile": "Res_Mobile-client_48_Light.svg",
    # Group icons (32 px set)
    "g_cloud": "AWS-Cloud-logo_32.svg",
    "g_region": "Region_32.svg",
    "g_vpc": "Virtual-private-cloud-VPC_32.svg",
    "g_private": "Private-subnet_32.svg",
    "g_public": "Public-subnet_32.svg",
    "g_dc": "Corporate-data-center_32.svg",
}

# AWS group styling (per AWS Architecture Icons guidance).
GROUPS = {
    "cloud": dict(stroke="#232F3E", dash=None, fill="none", icon="g_cloud", color="#232F3E"),
    "region": dict(stroke="#00A4A6", dash="6 4", fill="none", icon="g_region", color="#00A4A6"),
    "vpc": dict(stroke="#8C4FFF", dash=None, fill="none", icon="g_vpc", color="#8C4FFF"),
    "private": dict(stroke="#00A4A6", dash=None, fill="#E6F6F7", icon="g_private", color="#00A4A6"),
    "public": dict(stroke="#7AA116", dash=None, fill="#F2F6E8", icon="g_public", color="#248814"),
    "az": dict(stroke="#00A4A6", dash="8 4", fill="none", icon=None, color="#00A4A6"),
    "dc": dict(stroke="#7D8998", dash=None, fill="none", icon="g_dc", color="#5A6B86"),
    "generic": dict(stroke="#7D8998", dash="6 4", fill="none", icon=None, color="#5A6B86"),
    "proposed": dict(stroke="#B0084D", dash="6 4", fill="none", icon=None, color="#B0084D"),
}

STATUS_COLOURS = {
    "implemented": ("#E9F5E1", "#1D8102"),
    "partial": ("#FFF4E0", "#8A5300"),
    "proposed": ("#FCE8F0", "#B0084D"),
    "poc": ("#E6F2FF", "#0F5BB5"),
}


def text_width(s: str, size: float, bold: bool = False) -> float:
    return len(s) * size * (0.58 if bold else 0.53)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


class Diagram:
    def __init__(self, icon_root: Path, width: int, height: int, title: str,
                 subtitle: str, status: str, status_text: str, desc: str):
        self.icon_root = icon_root
        self.w, self.h = width, height
        self.title, self.subtitle = title, subtitle
        self.status, self.status_text = status, status_text
        self.desc = desc
        self.used: set[str] = set()
        self.layers = {"groups": [], "edges": [], "nodes": [], "labels": []}
        self._icon_cache: dict[str, Path] = {}

    # ---------- icons ----------
    def _icon_path(self, key: str) -> Path:
        name = ICONS[key]
        if name not in self._icon_cache:
            hits = [p for p in self.icon_root.rglob(name) if "__MACOSX" not in p.parts]
            if not hits:
                raise FileNotFoundError(f"Icon {name} not found under {self.icon_root}")
            self._icon_cache[name] = hits[0]
        return self._icon_cache[name]

    def _symbol(self, key: str) -> str:
        raw = self._icon_path(key).read_text(encoding="utf-8")
        vb = re.search(r'viewBox="([^"]+)"', raw).group(1)
        inner = re.search(r"<svg[^>]*>(.*)</svg>", raw, re.S).group(1)
        inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
        inner = re.sub(r'\s+id="[^"]*"', "", inner)
        inner = re.sub(r">\s+<", "><", inner).strip()
        return f'<symbol id="i-{key}" viewBox="{vb}">{inner}</symbol>'

    def _use(self, key: str, x: float, y: float, size: float) -> str:
        self.used.add(key)
        return f'<use href="#i-{key}" x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}"/>'

    # ---------- primitives ----------
    def text(self, x, y, s, size=12, color=INK, bold=False, anchor="middle", layer="labels", italic=False):
        weight = ' font-weight="bold"' if bold else ""
        style = ' font-style="italic"' if italic else ""
        self.layers[layer].append(
            f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{weight}{style}>{esc(s)}</text>')

    def group(self, kind, x, y, w, h, label, fill=None):
        st = dict(GROUPS[kind])
        if fill:
            st["fill"] = fill
        dash = f' stroke-dasharray="{st["dash"]}"' if st["dash"] else ""
        g = self.layers["groups"]
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="1.5"{dash}/>')
        tx = x + 8
        if st["icon"]:
            g.append(self._use(st["icon"], x, y, 26))
            tx = x + 34
        if label:
            g.append(f'<text x="{tx}" y="{y + 17}" font-size="12.5" font-weight="bold" fill="{st["color"]}">{esc(label)}</text>')

    def node(self, key, cx, cy, lines, size=48, dashed=False):
        """Service/resource icon centred on (cx, cy) with label lines beneath."""
        n = self.layers["nodes"]
        half = size / 2
        if dashed:
            wmax = max(text_width(l, 12, i == 0) for i, l in enumerate(lines))
            bw = max(size, wmax) + 16
            bh = size + 16 * len(lines) + 16
            n.append(f'<rect x="{cx - bw / 2:g}" y="{cy - half - 8:g}" width="{bw:g}" height="{bh:g}" rx="6" fill="none" stroke="#B0084D" stroke-dasharray="4 3"/>')
        n.append(self._use(key, cx - half, cy - half, size))
        for i, line in enumerate(lines):
            self.text(cx, cy + half + 15 + i * 15, line, size=12 if i == 0 else 11,
                      color=INK if i == 0 else MUTED, bold=(i == 0), layer="nodes")
        return dict(cx=cx, cy=cy, half=half, lines=len(lines))

    def box(self, cx, cy, w, h, lines, dashed=False, fill="#F2F3F3", stroke="#7D8998"):
        """Non-AWS component (external system or unspecified element)."""
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.layers["nodes"].append(
            f'<rect x="{cx - w / 2:g}" y="{cy - h / 2:g}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.3"{dash}/>')
        top = cy - (len(lines) - 1) * 7.5 + 4
        for i, line in enumerate(lines):
            self.text(cx, top + i * 15, line, size=12 if i == 0 else 11,
                      color=INK if i == 0 else MUTED, bold=(i == 0), layer="nodes")

    def edge(self, pts, label=None, at=None, dashed=False, both=False, color=EDGE, lpos=0.5):
        """Orthogonal polyline. `at` = (x, y) for the label; otherwise placed on
        the longest segment at fraction `lpos`."""
        d = "M" + " L".join(f"{x:g},{y:g}" for x, y in pts)
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        start = ' marker-start="url(#arrow-start)"' if both else ""
        self.layers["edges"].append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6"{dash}{start} marker-end="url(#arrow)"/>')
        if label:
            if at is None:
                segs = list(zip(pts, pts[1:]))
                (x1, y1), (x2, y2) = max(segs, key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))
                at = (x1 + (x2 - x1) * lpos, y1 + (y2 - y1) * lpos)
            self.edge_label(at[0], at[1], label)

    def edge_label(self, x, y, label):
        lines = label.split("\n")
        w = max(text_width(l, 11) for l in lines) + 10
        h = 15 * len(lines) + 4
        self.layers["labels"].append(
            f'<rect x="{x - w / 2:g}" y="{y - h / 2:g}" width="{w:g}" height="{h}" rx="3" fill="#FFFFFF" fill-opacity="0.95"/>')
        for i, l in enumerate(lines):
            self.text(x, y - h / 2 + 13 + i * 15, l, size=11, color="#37475A", layer="labels")

    # ---------- chrome ----------
    def _header(self):
        out = [f'<rect x="0" y="0" width="{self.w}" height="{self.h}" fill="#FFFFFF"/>',
               f'<text x="30" y="40" font-size="22" font-weight="bold" fill="{INK}">{esc(self.title)}</text>',
               f'<text x="30" y="64" font-size="13" fill="{MUTED}">{esc(self.subtitle)}</text>']
        bg, fg = STATUS_COLOURS[self.status]
        tw = text_width(self.status_text, 12, True) + 24
        x = self.w - 30 - tw
        out.append(f'<rect x="{x:g}" y="22" width="{tw:g}" height="26" rx="13" fill="{bg}" stroke="{fg}"/>')
        out.append(f'<text x="{x + tw / 2:g}" y="39.5" font-size="12" font-weight="bold" fill="{fg}" text-anchor="middle">{esc(self.status_text)}</text>')
        return out

    def _legend(self):
        y = self.h - 26
        out = [f'<line x1="30" y1="{y - 22}" x2="{self.w - 30}" y2="{y - 22}" stroke="#D5DBDB"/>']
        x = 30
        items = [("solid", "Request / data flow"), ("dashed", "Planned, proposed or logical relationship")]
        for style, label in items:
            dash = ' stroke-dasharray="6 4"' if style == "dashed" else ""
            out.append(f'<path d="M{x},{y - 4} L{x + 34},{y - 4}" stroke="{EDGE}" stroke-width="1.6"{dash} marker-end="url(#arrow)"/>')
            out.append(f'<text x="{x + 42}" y="{y}" font-size="11" fill="{MUTED}">{esc(label)}</text>')
            x += 42 + text_width(label, 11) + 30
        note = "Anonymised logical architecture. Icons: AWS Architecture Icons. Not a configuration inventory."
        out.append(f'<text x="{self.w - 30}" y="{y}" font-size="11" fill="{MUTED}" text-anchor="end" font-style="italic">{esc(note)}</text>')
        return out

    def render(self) -> str:
        header = self._header()
        legend = self._legend()
        body = []
        for layer in ("groups", "edges", "nodes", "labels"):
            body.extend(self.layers[layer])
        defs = [self._symbol(k) for k in sorted(self.used)]
        markers = (
            f'<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{EDGE}"/></marker>'
            f'<marker id="arrow-start" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{EDGE}"/></marker>')
        return "\n".join([
            '<?xml version="1.0" encoding="UTF-8"?>',
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img" '
            f'aria-labelledby="t d" font-family="{FONT}">',
            f'<title id="t">{esc(self.title)}</title>',
            f'<desc id="d">{esc(self.desc)}</desc>',
            "<defs>" + markers + "".join(defs) + "</defs>",
            *header, *body, *legend,
            "</svg>", ""])
