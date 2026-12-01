import pandas as pd

# 1. DIZIONARIO E LISTA: rappresentiamo i criteri di valutazione (scala L0-L3)
valutazioni = [
    {
        "modello": "Model_Alpha",
        "requisito_gpai": "Systemic Risk Assessment",
        "score_umano": 2,      # L2: Controlli parziali ma tracciabili
        "score_llm_judge": 3   # L3: L'LLM tende a sovrastimare (bias!)
    },
    {
        "modello": "Model_Beta",
        "requisito_gpai": "Incident Reporting & Audit Trail",
        "score_umano": 1,      # L1: Solo dichiarazioni generiche
        "score_llm_judge": 1   # L1: Accordo pieno tra umano e LLM
    },
    {
        "modello": "Model_Gamma",
        "requisito_gpai": "Reversibility & Rollback Triggers",
        "score_umano": 0,      # L0: Assente
        "score_llm_judge": 1   # L1: Disaccordo
    }
]

# 2. DATAFRAME (pandas): trasformiamo la lista in una tabella strutturata
df = pd.DataFrame(valutazioni)

# 3. CALCOLO METRICA: verifichiamo dove il giudizio umano e quello AI coincidono
df["accordo"] = df["score_umano"] == df["score_llm_judge"]
percentuale_accordo = df["accordo"].mean() * 100

# 4. OUTPUT E SALVATAGGIO: stampiamo il risultato e creiamo un CSV tracciabile
print(df)
print(f"\nAccordo semplice tra valutatore umano e LLM-judge: {percentuale_accordo:.1f}%")
df.to_csv("risultati_preliminari.csv", index=False)
