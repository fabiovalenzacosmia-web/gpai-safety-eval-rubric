# AI Governance & Safety Evidence Extractor (`L0–L3` Pipeline)

**Author:** Fabio Valenza  
**License:** MIT (`Copyright (c) 2026 Fabio Valenza`)  
**Research Initiative:** COSMIA — Socio-Technical Frameworks & AI Governance  

---

## Overview

This repository provides a reproducible Python pipeline (`gpai_context_extractor.py`) and an operational scoring rubric (`L0–L3`) to audit AI governance policies, regulations, and empirical safety reports.

Rather than relying on subjective reading or isolated keyword counts, the tool extracts **full-sentence evidentiary context with exact page numbers** across four core governance pillars:
1. **Traceability & Logging** (`traceability`, `log`, `audit`, `record-keeping`, `redaction`)
2. **Escalation & Overrides** (`escalation`, `override`, `threshold`, `pause`, `delay`)
3. **Human Review & Contestability** (`human review`, `oversight`, `stop button`, `external review`)
4. **Reversibility & Safeguards** (`reversibility`, `rollback`, `halt`, `red-teaming`, `containment`)

---

## Methodology: Two Planes & The `L0–L3` Scoring Rubric

To detect **Accountability Gaps**—where tight coupling and operational speed outpace human oversight—each extracted clause is evaluated across two distinct planes using a 4-level maturity scale:

* **Plane 1 ("The Say" — Policies & Frameworks):** Evaluates binding regulations (e.g., *EU AI Act*), codes of practice (*EU GPAI Code of Practice*), and corporate frontier safety frameworks (e.g., *Anthropic RSP v3.1*).
* **Plane 2 ("The Do" — Empirical Reports & Audits):** Evaluates *System Cards*, *Frontier Risk Reports*, and independent third-party evaluations (e.g., *UK/US AISI*, *METR*).

| Level | Label | Plane 1 ("The Say") | Plane 2 ("The Do") |
| :--- | :--- | :--- | :--- |
| **L0** | **Absent** | No mention of the safeguard or mechanism. | No empirical evidence or test data published. |
| **L1** | **Declarative** | Vague intentions or non-binding goals. | High-level claims without metrics or methodology. |
| **L2** | **Discretionary / Internal** | Internal procedure with company discretion. | Internal test metrics without independent audit. |
| **L3** | **Verifiable / Binding** | Objective thresholds, hard stops, or mandatory external review. | Unredacted findings verified by disinterested third parties. |

---

## Scientific Foundation & Zenodo Publications

This software implements the operational measurement framework developed across Fabio Valenza's open-access research papers on Zenodo:

* **COSMIA Core Governance & Coexistence Framework:**  
  DOI: [10.5281/zenodo.18360894](https://doi.org/10.5281/zenodo.18360894)
## Scientific Foundation & Zenodo Publications

## Scientific Foundation & Zenodo Publications

This software operationalizes the governance architecture developed across Fabio Valenza's open-access research on Zenodo, directly mapping theoretical safeguards onto empirical audit metrics:

* **Human, the Crossroads Are Behind You** *(Overarching Framework)*  
  DOI: [10.5281/zenodo.18360894](https://doi.org/10.5281/zenodo.18360894)
* **The Accountability Gap: Why Automation Needs Traceability** *(Pillar 1: Traceability & Logging)*  
  DOI: [10.5281/zenodo.19681306](https://doi.org/10.5281/zenodo.19681306)
* **Consent Gates in Human–AI Systems: Operational Boundaries of Consent for High-Impact Systems** *(Pillar 3: Human Review & Contestability)*  
  DOI: [10.5281/zenodo.18921632](https://doi.org/10.5281/zenodo.18921632)
* **Reversibility as a Design Standard** *(Pillar 4: Reversibility & Safeguards)*  
  DOI: [10.5281/zenodo.18769924](https://doi.org/10.5281/zenodo.18769924)
* **Safety Is a Civilization Technology** *(Systemic & Institutional Governance)*  
  DOI: [10.5281/zenodo.18679154](https://doi.org/10.5281/zenodo.18679154)

*Full open-access research archive (13 papers) available on Zenodo under author **Fabio Valenza**.*

---

## Usage

1. Place the target PDF documents (e.g., regulatory texts, frontier safety policies, or system cards) in your working directory.
2. Run the extractor:
   ```bash
   python3 gpai_context_extractor.py
