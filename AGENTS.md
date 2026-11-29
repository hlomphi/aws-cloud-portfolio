# Portfolio Engineering and Automation Guidelines

## Objective

Maintain a professional portfolio showcasing IT leadership, AWS solutions architecture, cloud engineering, generative AI, DevOps and enterprise infrastructure experience.

## Professional profile

- Mohlomphehi B. Thabethe
- IT Lead | Cloud Engineer | AWS Solutions Architect
- 20+ years of IT experience
- 5+ years of cloud engineering experience
- AWS Certified Solutions Architect – Associate (confirmed)
- No other certification may be listed as achieved unless the owner confirms it with verifiable evidence
- BSc Business & IT — in progress (never present as completed)

## Operating rules

- Work autonomously within the approved task scope.
- Minimise unnecessary user intervention.
- Use British English.
- Maintain consistent formatting across all documentation.
- Do not fabricate achievements, qualifications, metrics or technical implementations.
- Flag missing or contradictory information for review.

## Confidentiality

- Never disclose client names, logos, domains or identifying combinations of dates, locations and workload details.
- Never expose credentials, AWS account IDs, ARNs, IP addresses, private endpoints or confidential business information.
- Use anonymised project titles and independently redrawn architecture diagrams.
- Never reproduce proprietary client source code or diagrams.
- Do not commit original confidential source documents.
- Keep any client-name denylist in the untracked file `.confidential-denylist.txt` (see `scripts/validate_portfolio.py`).

## Case study standard

Each case study should include: status summary, business problem, objective, architecture and diagram, design decisions, security, reliability and scalability, cost optimisation, personal role, implementation status table, verified outcomes and lessons learned.

## Accuracy requirements

- Distinguish proposed architectures, proofs of concept and evaluated options from deployed solutions.
- Distinguish projected savings from realised savings.
- Distinguish personal contributions from team achievements.
- Use supplied evidence for measurable outcomes.
- Do not assume that a planned implementation was completed.

## Architecture diagrams

- Edit `diagrams/src/project_N.py` and rebuild with `diagrams/build.py`; do not hand-edit the SVGs.
- Use official AWS Architecture Icons and AWS group conventions.
- Show security and network boundaries only where they are supported by evidence.
- Draw proposed or planned elements with dashed lines.
- Ensure diagrams match the documented implementation status.

## Git workflow

- Never commit directly to `main`; use a branch and pull request per work package.
- Run `python scripts/validate_portfolio.py` before opening or merging a pull request.
- Never rewrite history or force-push without separate explicit owner approval.
- Merge only with owner approval and after the publication release gate is satisfied.

## Completion report

For every work package, provide: summary of changes, files changed, validation results, outstanding questions or risks, and branch and pull request URL.

The repository owner retains final approval authority.
