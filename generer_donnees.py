import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

villes = ["Paris", "Lyon", "Marseille", "Lille", "Bordeaux"]
clients = pd.DataFrame({
    "client_id": range(1, 201),
    "ville": rng.choice(villes, 200, p=[0.4, 0.2, 0.15, 0.15, 0.1]),
    "offre": rng.choice(["Essentiel", "Premium"], 200, p=[0.7, 0.3]),
    "age": rng.integers(18, 70, 200),
})

n = 3000
categories = ["courses", "transport", "loisirs", "logement", "restaurants", "sante"]
dates = pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 273, n), unit="D")
cat = rng.choice(categories, n, p=[0.3, 0.2, 0.15, 0.1, 0.18, 0.07])
base = {"courses": 45, "transport": 25, "loisirs": 60, "logement": 650, "restaurants": 30, "sante": 40}
montant = np.array([-round(rng.gamma(2, base[c] / 2), 2) for c in cat])
tx = pd.DataFrame({
    "transaction_id": range(100001, 100001 + n),
    "date": dates,
    "client_id": rng.integers(1, 201, n),
    "categorie": cat,
    "montant": montant,
    "canal": rng.choice(["carte", "virement", "prelevement"], n, p=[0.7, 0.1, 0.2]),
})
sal = pd.DataFrame({
    "transaction_id": range(200001, 200001 + 200 * 9),
    "date": [pd.Timestamp(2026, m, 28) for m in range(1, 10) for _ in range(200)],
    "client_id": [c for _ in range(1, 10) for c in range(1, 201)],
    "categorie": "salaire",
    "montant": [round(rng.normal(2300, 600), 2) for _ in range(1800)],
    "canal": "virement",
})
tx = pd.concat([tx, sal]).sort_values("date").reset_index(drop=True)
tx["date"] = tx["date"].dt.strftime("%Y-%m-%d")

tx.to_csv("transactions.csv", index=False)
clients.to_csv("clients.csv", index=False)

brut = tx.sample(600, random_state=1).copy()
brut = pd.concat([brut, brut.head(25)])
brut.loc[brut.sample(40, random_state=2).index, "categorie"] = np.nan
brut["montant"] = brut["montant"].map(lambda x: f"{x:.2f}".replace(".", ","))
brut["canal"] = brut["canal"].str.upper().where(rng.random(len(brut)) < 0.3, brut["canal"])
brut.to_csv("transactions_brutes.csv", index=False, sep=";")

print(tx.shape, clients.shape, brut.shape)
