import pdfplumber
import pandas as pd

# 1. File PDF da analizzare (deve trovarsi nella cartella gpai-eval)
nome_pdf = "documento_test.pdf"

# 2. Criteri di governance e parole chiave da cercare nel testo
criteri_ricerca = {
    "Traceability & Logging": ["traceability", "log", "logging", "evidentiary trail"],
    "Escalation & Overrides": ["escalation", "override", "thresholds", "warning"],
    "Human Review & Contestability": ["human review", "contestability", "oversight", "intervention"],
    "Reversibility & Safeguards": ["reversibility", "rollback", "pause", "safeguard"]
}

risultati_estrazione = []

# 3. Apertura e scansione pagina per pagina del PDF
with pdfplumber.open(nome_pdf) as pdf:
    totale_pagine = len(pdf.pages)
    print(f"Documento caricato: {nome_pdf} ({totale_pagine} pagine)\n")

    for criterio, keywords in criteri_ricerca.items():
        pagine_trovate = []
        occorrenze_totali = 0

        for numero_pagina, pagina in enumerate(pdf.pages, start=1):
            testo = (pagina.extract_text() or "").lower()
            conteggio_pagina = sum(testo.count(kw) for kw in keywords)

            if conteggio_pagina > 0:
                pagine_trovate.append(numero_pagina)
                occorrenze_totali += conteggio_pagina

        # Assegnazione preliminare automatica L0-L3 basata sulla densità di evidenze
        if occorrenze_totali == 0:
            livello_preliminare = "L0 (Assente)"
        elif occorrenze_totali < 5:
            livello_preliminare = "L1 (Menzioni isolate)"
        elif occorrenze_totali < 15:
            livello_preliminare = "L2 (Trattazione strutturata)"
        else:
            livello_preliminare = "L3 (Copertura sistematica)"

        risultati_estrazione.append({
            "criterio_governance": criterio,
            "occorrenze": occorrenze_totali,
            "pagine_rilevanti": str(pagine_trovate[:8]),
            "livello_preliminare": livello_preliminare
        })

# 4. Creazione tabella strutturata ed esportazione CSV
df_pdf = pd.DataFrame(risultati_estrazione)
print(df_pdf.to_string(index=False))
df_pdf.to_csv("estrazione_evidenze_pdf.csv", index=False)
