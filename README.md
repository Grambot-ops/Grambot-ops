<p align="center">
  <a href="https://mmt-labs.be/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/m-dark.svg">
      <img src="assets/m-light.svg" width="56" height="56" alt="m. logo">
    </picture>
  </a>
</p>

<h1 align="center">Maximus Mukiza</h1>

<p align="center">
  <b>DevSecOps & AI Infrastructure Engineer</b> at VanRoey · MSc Cybersecurity student at University West<br>
  I build secure automation and self-hosted AI for a Security Operations Center.
</p>

<p align="center">
  <a href="https://mmt-labs.be/">mmt-labs.be</a> ·
  <a href="https://www.linkedin.com/in/maximus-mukiza/">LinkedIn</a> ·
  <a href="mailto:mukizamaximus08@gmail.com">Email</a>
</p>

---

## What I do

I build and run the automation platform behind VanRoey's SOC. That code is private, so the write-up lives on [mmt-labs.be](https://mmt-labs.be/#vanroey). The short version:

- **Self-hosted AI alert triage.** Open-weight models served with vLLM on company hardware, so alert data never leaves the building. Several independent verdicts per alert; when they disagree, an analyst decides. The AI only advises: it writes a note and never closes or re-prioritises a ticket.
- **SOAR pipeline.** Poller, enrichment worker and ticketing engine connected by RabbitMQ, with threat-intel enrichment and deduplicated tickets. Built to survive outages without creating wrong tickets. It started as my bachelor thesis.
- **Azure platform as code.** OpenTofu with Terragrunt, OIDC workload identity instead of stored secrets, and features shipped behind switches that default to off.
- **Shift-left CI/CD.** Trivy, Checkov, Gitleaks and pip-audit gates on every pull request, with SHA-pinned actions.

How I work: fix first, find the root cause, fix the fix, then share it with the team.

## Public projects

| Project | What it is |
|---|---|
| [**RAG-Tutorial**](https://github.com/Grambot-ops/RAG-Tutorial) | *In progress.* A hands-on Rust guide that builds three kinds of RAG (long-context, vector search with reranking, multimodal) and compares when each one wins. |
| [**PersonaForge**](https://github.com/Grambot-ops/PersonaForge) | Source of [mmt-labs.be](https://mmt-labs.be/): React 19 and Vite, pre-rendered, bilingual (EN/NL), deployed through GitHub Actions with pinned actions and Dependabot. |
| [**REACT-SEC-OPS**](https://github.com/Grambot-ops/REACT-SEC-OPS) | A three-tier app on AWS (React, Node.js, Aurora PostgreSQL) with the core infrastructure in OpenTofu, including how I diagnosed a lab IAM policy that blocked full automation. |
| [**Terraflask**](https://github.com/Grambot-ops/Terraflask) | A Flask CRUD app deployed on AWS with Terraform. |
| [**bicep-flex**](https://github.com/Grambot-ops/bicep-flex) | A Flask app on Azure with Bicep: private subnet, public load balancer, pull-only registry access. |
| [**Aphelios_damage**](https://github.com/Grambot-ops/Aphelios_damage) | Just for fun: a League of Legends damage simulator that finds the strongest item build for Aphelios. |

## Stack

**Cloud & IaC:** Azure · AWS · OpenTofu / Terraform · Terragrunt · Bicep · Pulumi<br>
**Platform:** Kubernetes · Talos Linux · ArgoCD · Crossplane · Cilium · Docker<br>
**Security:** SentinelOne · Trivy · Checkov · Gitleaks · Vault · MISP<br>
**AI infrastructure:** vLLM · llama.cpp · Qdrant · evaluation harnesses<br>
**Code & automation:** Python · Rust · TypeScript · Bash · PowerShell · RabbitMQ · GitHub Actions · GitLab CI<br>
**Daily driver:** Arch Linux

## Certifications

[Cisco DevNet Associate](https://www.credly.com/badges/9cee57b1-81ea-4c72-b29e-fb78455ce47b) ·
[SentinelOne Singularity AI SIEM Foundations](https://university.sentinelone.com/c/xbkA94MmS3WO2wK09hLaIQ) ·
[SentinelOne Singularity Cloud Security Foundations](https://university.sentinelone.com/c/4px8ynuPQcCOT_E1j5dmVQ) ·
LPI Linux Essentials ·
Chainguard AI/ML Guardian ·
Chainguard Vulnslayer ·
Linux Foundation Introduction to Platform Engineering

## Off the clock

Gym, motorcycles, competitive games and soulslikes. *"Hesitation is defeat."*

Always up for a conversation about cloud security, self-hosted AI or Rust.
