# Sytle-Cloud

A production-grade, threat-centric Automated Cloud & Infrastructure Auditor built to scale iteratively. Developed using an intentional, modular architecture, this project serves as a case study in evolutionary software engineering moving systematically from a foundational compliance scanner into an advanced attack path analyzer.

## Architectural Evolution Roadmap

Following rigorous development paradigms, this project tracks its maturity across clearly defined engineering milestones. You can explore the historical code state for any milestone via Git Tags.

*   **v1.0.0 (Current MVP)**: Baseline engine architecture, abstract service interfaces, decoupled AWS S3 audit module, robust logging configurations, and secure API error-boundary handling.
*   **v2.0.0 (Next Milestone)**: High-velocity parallel processing (`ThreadPoolExecutor`), granular contextual mapping to the MITRE ATT&CK Cloud Matrix, and graph database node/edge output formatting.
*   **vx.x.x(Long-Term)**: Multi-Cloud structural expansion (Azure/GCP providers) and automated, cloud-native infrastructure remediation playbooks.


## Repository Structure

```text
├── core/               # Engine bootstrap and abstract structural definitions
├── scanners/           # Target-specific cloud service audit modules
├── reporters/          # Pluggable analytical report generators (JSON, Graph data)
├── .gitignore          # Environment and secret exclusion configurations
├── LICENSE             # GNU General Public License v3 (Copyleft Protection)
├── requirements.txt    # Managed project dependencies
└── main.py             # CLI application entrypoint
```

## Quick Start

### Prerequisites
* Python 3.10+
* Local AWS credentials configured via AWS CLI (`~/.aws/credentials`)

### Installation & Execution
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd sytle-cloud
   ```
2. Install the necessary dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the baseline Version 1 scan:
   ```bash
   python main.py --provider aws --region us-east-1
   ```

## Target Threat Mappings
Discovered configuration vulnerabilities are structuralized to map seamlessly to **MITRE ATT&CK Cloud Matrix** sub techniques, establishing the relational data dependencies required for complex downstream graph generation.

## License
This project is licensed under the GNU General Public License v3 (GPL-3.0). Anyone may copy, modify, and distribute this software, but all derivative works must remain open-source, give prominent attribution to the original author (**Syed Rafan**), and carry the same strong copyleft protections. Commercial sale or closed-source rebranding of this work without explicit open attribution is strictly prohibited by law.
