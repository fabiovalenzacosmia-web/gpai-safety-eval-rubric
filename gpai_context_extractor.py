#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GPAI & AI Governance Context Extractor (L0–L3 Evidence Pipeline)
Copyright (c) 2026 Fabio Valenza
Licensed under the MIT License (see LICENSE file in the repository root).

Conceptual Framework & Zenodo Publications:
- COSMIA Research Initiative — Human–AI Coexistence & Systemic Governance
- Primary Zenodo Archive: https://doi.org/10.5281/zenodo.18360894
"""


import re
import warnings
import pdfplumber
import pandas as pd

# Silenzia gli avvisi innocui delle librerie PDF
warnings.filterwarnings("ignore")

# Elenco dei PDF in inglese da analizzare automaticamente
file_da_analizzare = ["anthropic_rsp.pdf", "gpai_code_en.pdf"]

# Criteri di governance e parole chiave
criteri_ricerca = {
    "Traceability & Logging": ["traceability", "log", "logging", "evidentiary trail", "audit"],
    "Escalation & Overrides": ["escalation", "override", "thresholds", "threshold", "warning"],
    "Human Review & Contestability": ["human review", "contestability", "oversight", "intervention"],
    "Reversibility & Safeguards": ["reversibility", "rollback", "pause", "safeguard", "mitigation"]
}

for nome_pdf in file_da_analizzare:
    estrazioni_contesto = []
    print("=" * 65)
    with pdfplumber.open(nome_pdf) as pdf:
        totale_pagine = len(pdf.pages)
        print(f"Elaborazione di {nome_pdf} ({totale_pagine} pagine)...")

        for numero_pagina, pagina in enumerate(pdf.pages, start=1):
            if numero_pagina % 20 == 0 or numero_pagina == totale_pagine:
                print(f"  -> Analizzate {numero_pagina}/{totale_pagine} pagine...")

            testo_grezzo = pagina.extract_text() or ""
            testo_pulito = " ".join(testo_grezzo.split())
            frasi = re.split(r'(?<=[.!?])\s+', testo_pulito)

            for frase in frasi:
                frase_lower = frase.lower()
                for criterio, keywords in criteri_ricerca.items():
                    if any(re.search(rf"\b{re.escape(kw)}\b", frase_lower) for kw in keywords):
                        estrazioni_contesto.append({
                            "documento": nome_pdf,
                            "pagina": numero_pagina,
                            "criterio": criterio,
                            "evidenza_estratta": frase.strip(),
                            "score_umano_L0_L3": ""
                        })

    df_evidenze = pd.DataFrame(estrazioni_contesto)
    nome_csv = nome_pdf.replace(".pdf", "_evidenze_L0_L3.csv")
    df_evidenze.to_csv(nome_csv, index=False)

    print(f"\nTotale frasi-evidenza estratte da {nome_pdf}: {len(df_evidenze)}")
    if not df_evidenze.empty:
        print(df_evidenze[["pagina", "criterio", "evidenza_estratta"]].head(5).to_string(index=False))
    print(f"File salvato: {nome_csv}\n")
