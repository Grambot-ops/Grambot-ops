<p align="center">
  <a href="https://mmt-labs.be/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
      <img src="assets/banner-light.svg" width="100%" alt="The Lorenz butterfly: two trajectories that start almost together and split apart">
    </picture>
  </a>
</p>

<h1 align="center">Maximus Mukiza</h1>

<p align="center">
  <b>DevSecOps & AI Infrastructure Engineer</b> at VanRoey · MSc Cybersecurity student at University West
</p>

<p align="center">
  <a href="https://mmt-labs.be/"><img src="https://img.shields.io/badge/mmt--labs.be-portfolio-6b4bc4?style=for-the-badge&labelColor=1b1b25" height="32" alt="Portfolio: mmt-labs.be"></a>&nbsp;
  <a href="https://www.linkedin.com/in/maximus-mukiza/"><img src="https://skillicons.dev/icons?i=linkedin" height="32" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:mukizamaximus08@gmail.com"><img src="https://skillicons.dev/icons?i=gmail" height="32" alt="Email"></a>
</p>

## What I do

I build and run the automation platform behind VanRoey's Security Operations Center. That code is private, so the write-up lives on [mmt-labs.be](https://mmt-labs.be/#vanroey).

- **Self-hosted AI alert triage.** Open-weight models served with vLLM on company hardware, so alert data never leaves the building. Several independent verdicts per alert; when they disagree, an analyst decides. The AI only advises: it writes a note and never closes or re-prioritises a ticket.
- **SOAR pipeline.** Poller, enrichment worker and ticketing engine connected by RabbitMQ, with threat-intel enrichment and deduplicated tickets, built to survive outages without creating wrong tickets. It started as my bachelor thesis.
- **Azure platform as code.** OpenTofu with Terragrunt, OIDC workload identity instead of stored secrets, and features shipped behind switches that default to off.
- **Shift-left CI/CD.** Trivy, Checkov, Gitleaks and pip-audit gates on every pull request, with SHA-pinned actions.

How I work: fix first, find the root cause, fix the fix, then share it with the team.

## Stack

<p>
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py%2Crust%2Cts%2Cbash%2Cpowershell%2Cazure%2Caws%2Cterraform%2Ckubernetes%2Cdocker&theme=light">
    <img src="https://skillicons.dev/icons?i=py,rust,ts,bash,powershell,azure,aws,terraform,kubernetes,docker&theme=dark" alt="Python, Rust, TypeScript, Bash, PowerShell, Azure, AWS, Terraform, Kubernetes, Docker">
  </picture>
  <br>
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=githubactions%2Cgitlab%2Crabbitmq%2Cprometheus%2Cgrafana%2Clinux%2Carch%2Creact%2Cvite%2Cgit&theme=light">
    <img src="https://skillicons.dev/icons?i=githubactions,gitlab,rabbitmq,prometheus,grafana,linux,arch,react,vite,git&theme=dark" alt="GitHub Actions, GitLab, RabbitMQ, Prometheus, Grafana, Linux, Arch Linux, React, Vite, Git">
  </picture>
</p>

**Infrastructure & platform**<br>
![OpenTofu](https://img.shields.io/badge/OpenTofu-1b1b25?style=flat-square&logo=opentofu&logoColor=FFDA18)
![Terragrunt](https://img.shields.io/badge/Terragrunt-1b1b25?style=flat-square)
![Bicep](https://img.shields.io/badge/Bicep-1b1b25?style=flat-square)
![Pulumi](https://img.shields.io/badge/Pulumi-1b1b25?style=flat-square&logo=pulumi&logoColor=F7BF2A)
![Talos Linux](https://img.shields.io/badge/Talos_Linux-1b1b25?style=flat-square&logo=talos&logoColor=FF7300)
![Argo CD](https://img.shields.io/badge/Argo_CD-1b1b25?style=flat-square&logo=argo&logoColor=EF7B4D)
![Crossplane](https://img.shields.io/badge/Crossplane-1b1b25?style=flat-square)
![Cilium](https://img.shields.io/badge/Cilium-1b1b25?style=flat-square&logo=cilium&logoColor=F8C517)
![Vault](https://img.shields.io/badge/Vault-1b1b25?style=flat-square&logo=vault&logoColor=FFEC6E)

**Security**<br>
![SentinelOne](https://img.shields.io/badge/SentinelOne-1b1b25?style=flat-square)
![Trivy](https://img.shields.io/badge/Trivy-1b1b25?style=flat-square&logo=trivy&logoColor=8F7BFF)
![Checkov](https://img.shields.io/badge/Checkov-1b1b25?style=flat-square)
![Gitleaks](https://img.shields.io/badge/Gitleaks-1b1b25?style=flat-square)
![MISP](https://img.shields.io/badge/MISP-1b1b25?style=flat-square)
![VirusTotal](https://img.shields.io/badge/VirusTotal-1b1b25?style=flat-square&logo=virustotal&logoColor=8A9BFF)

**AI infrastructure**<br>
![vLLM](https://img.shields.io/badge/vLLM-1b1b25?style=flat-square&logo=vllm&logoColor=30A2FF)
![NVIDIA](https://img.shields.io/badge/NVIDIA-1b1b25?style=flat-square&logo=nvidia&logoColor=76B900)
![llama.cpp](https://img.shields.io/badge/llama.cpp-1b1b25?style=flat-square)
![Qdrant](https://img.shields.io/badge/Qdrant-1b1b25?style=flat-square&logo=qdrant&logoColor=FF5C7A)
![MLflow](https://img.shields.io/badge/MLflow-1b1b25?style=flat-square&logo=mlflow&logoColor=4FB6F0)

## Public projects

| Project | Built with | What it is |
|---|---|---|
| [**RAG-Tutorial**](https://github.com/Grambot-ops/RAG-Tutorial) | <img src="https://skillicons.dev/icons?i=rust" width="24" alt="Rust" title="Rust"> <img src="https://skillicons.dev/icons?i=docker" width="24" alt="Docker" title="Docker"> | *In progress.* A hands-on Rust guide that builds three kinds of RAG (long-context, vector search with reranking, multimodal) and compares when each one wins. |
| [**PersonaForge**](https://github.com/Grambot-ops/PersonaForge) | <img src="https://skillicons.dev/icons?i=react" width="24" alt="React" title="React"> <img src="https://skillicons.dev/icons?i=ts" width="24" alt="TypeScript" title="TypeScript"> <img src="https://skillicons.dev/icons?i=vite" width="24" alt="Vite" title="Vite"> <img src="https://skillicons.dev/icons?i=githubactions" width="24" alt="GitHub Actions" title="GitHub Actions"> | Source of [mmt-labs.be](https://mmt-labs.be/): pre-rendered, bilingual (EN/NL), deployed through GitHub Actions with pinned actions and Dependabot. |
| [**REACT-SEC-OPS**](https://github.com/Grambot-ops/REACT-SEC-OPS) | <img src="https://skillicons.dev/icons?i=react" width="24" alt="React" title="React"> <img src="https://skillicons.dev/icons?i=nodejs" width="24" alt="Node.js" title="Node.js"> <img src="https://skillicons.dev/icons?i=postgres" width="24" alt="PostgreSQL" title="PostgreSQL"> <img src="https://skillicons.dev/icons?i=aws" width="24" alt="AWS" title="AWS"> <img src="https://skillicons.dev/icons?i=docker" width="24" alt="Docker" title="Docker"> | A three-tier app on AWS with the core infrastructure in OpenTofu, including how I diagnosed a lab IAM policy that blocked full automation. |
| [**Terraflask**](https://github.com/Grambot-ops/Terraflask) | <img src="https://skillicons.dev/icons?i=flask" width="24" alt="Flask" title="Flask"> <img src="https://skillicons.dev/icons?i=aws" width="24" alt="AWS" title="AWS"> <img src="https://skillicons.dev/icons?i=terraform" width="24" alt="Terraform" title="Terraform"> <img src="https://skillicons.dev/icons?i=docker" width="24" alt="Docker" title="Docker"> | A Flask CRUD app deployed on AWS with Terraform. |
| [**bicep-flex**](https://github.com/Grambot-ops/bicep-flex) | <img src="https://skillicons.dev/icons?i=flask" width="24" alt="Flask" title="Flask"> <img src="https://skillicons.dev/icons?i=azure" width="24" alt="Azure" title="Azure"> <img src="https://skillicons.dev/icons?i=docker" width="24" alt="Docker" title="Docker"> | A Flask app on Azure with Bicep: private subnet, public load balancer, pull-only registry access. |
| [**Aphelios_damage**](https://github.com/Grambot-ops/Aphelios_damage) | <img src="https://skillicons.dev/icons?i=py" width="24" alt="Python" title="Python"> | Just for fun: a League of Legends damage simulator that finds the strongest item build for Aphelios. |

## Recently shipped

<!-- recent:start -->
- **[PersonaForge](https://github.com/Grambot-ops/PersonaForge)** · [Make grow + rest the butterfly behaviour; remove the design preview panel](https://github.com/Grambot-ops/PersonaForge/commit/65bb4961d2e8c03c17f267aa0d3f8ab6c7f9a17c) · <sub>28 Nov 2026</sub>
- **[RAG-Tutorial](https://github.com/Grambot-ops/RAG-Tutorial)** · [0.1 workspace is done](https://github.com/Grambot-ops/RAG-Tutorial/commit/8f1384fd48c933c024f5d8c48e47eb08891b882d) · <sub>01 Nov 2026</sub>
<!-- recent:end -->

<sub>This list updates itself every day through a GitHub Action in this repo.</sub>

## Certifications

<p>
  <a href="https://www.credly.com/badges/9cee57b1-81ea-4c72-b29e-fb78455ce47b"><img src="https://img.shields.io/badge/Cisco-DevNet_Associate-1BA0D7?style=for-the-badge&logo=cisco&logoColor=white&labelColor=1b1b25" alt="Cisco DevNet Associate"></a>
  <a href="https://university.sentinelone.com/c/xbkA94MmS3WO2wK09hLaIQ"><img src="https://img.shields.io/badge/SentinelOne-AI_SIEM_Foundations-6b4bc4?style=for-the-badge&labelColor=1b1b25" alt="SentinelOne Singularity AI SIEM Foundations"></a>
  <a href="https://university.sentinelone.com/c/4px8ynuPQcCOT_E1j5dmVQ"><img src="https://img.shields.io/badge/SentinelOne-Cloud_Security_Foundations-6b4bc4?style=for-the-badge&labelColor=1b1b25" alt="SentinelOne Singularity Cloud Security Foundations"></a>
  <img src="https://img.shields.io/badge/LPI-Linux_Essentials-F5B700?style=for-the-badge&logo=linux&logoColor=white&labelColor=1b1b25" alt="LPI Linux Essentials">
  <img src="https://img.shields.io/badge/Chainguard-AI%2FML_Guardian-4445E7?style=for-the-badge&logo=chainguard&logoColor=white&labelColor=1b1b25" alt="Chainguard AI/ML Guardian">
  <img src="https://img.shields.io/badge/Chainguard-Vulnslayer-4445E7?style=for-the-badge&logo=chainguard&logoColor=white&labelColor=1b1b25" alt="Chainguard Vulnslayer">
  <img src="https://img.shields.io/badge/Linux_Foundation-Platform_Engineering-003778?style=for-the-badge&logo=linuxfoundation&logoColor=white&labelColor=1b1b25" alt="Linux Foundation Introduction to Platform Engineering">
</p>

---

<p align="center"><sub>Off the clock: gym, motorcycles, competitive games and soulslikes. <i>Hesitation is defeat.</i></sub></p>
