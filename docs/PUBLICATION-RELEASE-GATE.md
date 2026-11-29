# Portfolio publication release gate

**Status: READY FOR MERGE ON OWNER CONFIRMATION.** Technical, confidentiality and documentation checks below are complete. Merge of PR #3 waits only for the owner's confirmation of publication rights (item marked ⏳). History remediation is optional and requires separate approval.

## Confidentiality and intellectual property

- [x] All seven SVGs and their Python sources inspected for client names, logos, domains, email addresses, account IDs, ARNs, endpoints, network identifiers and identifying operational detail. Region names and operating dates were removed from diagrams 1 and 4.
- [x] Original PNGs visually inspected at full resolution, including all historical commits (three files, identical across history). Findings: Eraser branding; no client names, domains, credentials, account IDs or ARNs visible; diagrams 2 and 3 contain detailed configuration and a distinctive workload profile (see *Historical exposure*).
- [x] Replacement diagrams independently redrawn from the documented architectures; no proprietary client diagram is copied. Intentional redactions: Region names, dates, capacities, workload names, instance sizing, rate limits.
- [ ] ⏳ **Owner to confirm** the right to publish each case study (anonymised) given any employer or client ownership of the underlying work. Removal of branding alone does not establish this.
- [x] Historical sensitive content assessed; destructive remediation not performed (requires separate explicit approval).

## Architecture and documentation quality

- [x] Generic Graphviz boxes replaced with official AWS Architecture Icons (asset package 31 July 2026), with reproducible Python sources (`diagrams/src`) and builder (`diagrams/build.py`).
- [x] Service naming, boundaries, authentication flows, encryption, lifecycle and implemented/proposed status checked against each case study.
- [x] All seven diagrams rendered in a browser and checked for clipped or overlapping labels; each has an accessible `<title>` and `<desc>`.
- [x] Internal Markdown links and image links validated by `scripts/validate_portfolio.py`.
- [x] Outcome metrics and certification claims checked: only AWS Certified Solutions Architect – Associate listed as achieved; degree shown as in progress; projected savings labelled as projected.

## Release and distribution

- [ ] Owner confirmation of publication rights recorded, then PR #3 marked ready and merged.
- [ ] Merged `main` and rendered portfolio verified.
- [ ] LinkedIn Featured links added by the owner and verified.

## Review evidence — 2026-11-29

| Check | Method | Result |
| --- | --- | --- |
| Secret scan, all branches and history | Gitleaks 8.21.2 (`git --log-opts=--all`), 42 commits | No leaks found |
| Secret scan, historical image files | Gitleaks `dir` scan of extracted PNG blobs | No leaks found |
| Pattern scan, full history patch text | Regex for AWS keys, ARNs, 12-digit IDs, IPv4, tokens, emails, URLs | Only W3C and LinkedIn URLs; no matches otherwise |
| Image metadata | PNG text chunk inspection | No embedded text metadata |
| Visual review of historical PNGs | Full-resolution crops | See *Historical exposure* |
| Repository checks | `python scripts/validate_portfolio.py` | Passed (links, diagrams, SVG self-containment, sensitive patterns, local client denylist, certifications) |
| Diagram rendering | Chromium, 1300 px viewport, each SVG | No clipped or overlapping labels |
| Mergeability | `gh pr view 3` | Mergeable; no conflicts with `main` |

### Historical exposure (no credentials found)

Earlier commits on `main` and in history contain anonymised but **potentially identifying** detail: a sector description of the media client combined with production volumes and archive size; the industry, Region, data volume, VM count and named workload types for the migration client; operating dates; and detailed configuration in the original PNGs. The current tip of `main` still shows the migration details until PR #3 is merged. No secret requires rotation.

Remediation options for the owner:

1. **Recommended minimum:** merge PR #3 so the public tip no longer shows these details.
2. **Optional, destructive:** rewrite history (for example with `git filter-repo`) to remove the three PNGs and earlier case-study text, force-push, and ask GitHub Support to purge cached views. Requires separate explicit approval because it rewrites public history and invalidates existing clones and links.

**Owner instruction on record:** conditional approval is granted for anonymised publication with client names and emblems removed. It does not authorise destructive history changes, nor does it replace third-party publication rights.
