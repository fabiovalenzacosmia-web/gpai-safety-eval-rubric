import pandas as pd
from sklearn.metrics import cohen_kappa_score

# Dati ampliati su 6 criteri della rubrica L0-L3
valutazioni = [
    {"modello": "Model_Alpha", "requisito_gpai": "Systemic Risk Assessment", "score_umano": 2, "score_llm_judge": 3},
    {"modello": "Model_Alpha", "requisito_gpai": "Incident Reporting", "score_umano": 2, "score_llm_judge": 2},
    {"modello": "Model_Beta",  "requisito_gpai": "Systemic Risk Assessment", "score_umano": 1, "score_llm_judge": 1},
    {"modello": "Model_Beta",  "requisito_gpai": "Reversibility & Rollback", "score_umano": 0, "score_llm_judge": 1},
    {"modello": "Model_Gamma", "requisito_gpai": "Audit Trail Integrity", "score_umano": 3, "score_llm_judge": 3},
    {"modello": "Model_Gamma", "requisito_gpai": "Reversibility & Rollback", "score_umano": 1, "score_llm_judge": 2}
]

df = pd.DataFrame(valutazioni)

# 1. Accordo semplice (grezzo)
df["accordo"] = df["score_umano"] == df["score_llm_judge"]
accordo_semplice = df["accordo"].mean() * 100

# 2. Cohen's Kappa (corregge l'accordo dovuto al caso)
# weights='quadratic' penalizza di più gli errori grandi (es. 0 vs 3) rispetto a quelli piccoli (es. 2 vs 3)
kappa_lineare = cohen_kappa_score(df["score_umano"], df["score_llm_judge"])
kappa_pesato = cohen_kappa_score(df["score_umano"], df["score_llm_judge"], weights="quadratic")

# 3. Misura del Lenient Bias (scarto medio: quanto l'LLM sovrastima rispetto all'umano)
df["bias_llm"] = df["score_llm_judge"] - df["score_umano"]
bias_medio = df["bias_llm"].mean()

print(df)
print(f"\n--- METRICHE DI AFFIDABILITÀ ---")
print(f"Accordo semplice: {accordo_semplice:.1f}%")
print(f"Cohen's Kappa (non pesato): {kappa_lineare:.3f}")
print(f"Cohen's Kappa (pesato quadratico): {kappa_pesato:.3f}")
print(f"Lenient Bias medio dell'LLM: +{bias_medio:.2f} punti")

df.to_csv("risultati_v2_kappa.csv", index=False)
