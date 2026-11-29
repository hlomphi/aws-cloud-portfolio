# Architecture diagrams

Each `project-N-architecture.svg` is generated from `src/project_N.py` with a small standard-library Python builder (`src/awsdiagram.py`). The SVGs are self-contained, so they render directly on GitHub.

## Rebuild

1. Download the AWS Architecture Icons asset package from <https://aws.amazon.com/architecture/icons/> and extract it.
2. Run:

   ```bash
   python diagrams/build.py --icons /path/to/extracted/Asset-Package
   # or a subset
   python diagrams/build.py --icons /path/to/extracted/Asset-Package --only 2 5
   ```

Python 3.9 or later is required; there are no third-party dependencies. The diagrams in this repository were built with the asset package released on 31 July 2026.

## Conventions

| Element | Meaning |
| --- | --- |
| Solid arrow | Request or data flow |
| Dashed arrow | Planned, proposed or logical relationship |
| AWS Cloud, Region, VPC, subnet and Availability Zone frames | AWS group styles from the icon guidance |
| Grey dashed frame | Logical grouping (for example, an evaluated option or an environment) |
| Magenta dashed frame | Proposed or planned scope |
| Grey rounded box | Non-AWS system, or an element intentionally left unspecified |
| Status badge (top right) | Implementation status of the whole case study |

Diagrams are anonymised logical architectures. They are not configuration inventories and do not include account IDs, resource names, network ranges or client branding.

## Icon licensing

The service, resource and group icons are © Amazon Web Services, Inc. or its affiliates and are used unmodified for architecture diagrams, as AWS permits for these assets. The raw icon package is not redistributed in this repository; only the rendered diagrams embed the icons they use.
