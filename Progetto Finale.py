import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import csv
import random
from datetime import datetime, timedelta

#ho creato direttamente il file CSV con python non avendo licenza excel disponibile (mi son fatto aiutare da AI per generare date casuali)

negozi = ["Milano", "Roma", "Napoli", "Firenze", "Torino", "Bologna"]
prodotti = ["Smartphone", "Laptop", "TV", "Tablet", "Smartwatch", "Lavatrice", "Frigorifero"]

def data_casuale():
    start_date = datetime(2025, 1, 1)
    end_date = datetime(2025, 12, 31)
    delta = end_date - start_date
    giorni_random = random.randint(0, delta.days)
    return (start_date + timedelta(days=giorni_random)).strftime("%Y-%m-%d")

file_csv = "vendite.csv"

try:
    with open(file_csv, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        # Intestazione
        writer.writerow(["Data", "Negozio", "Prodotto", "Quantità", "Prezzo_unitario"])
        
        # 30 righe di dati casuali
        for _ in range(30):
            data = data_casuale()
            negozio = random.choice(negozi)
            prodotto = random.choice(prodotti)
            quantita = random.randint(1, 10)  # da 1 a 10 pezzi
            prezzo = round(random.uniform(150, 1500), 2)  # prezzo tra 150 e 1500 €
            writer.writerow([data, negozio, prodotto, quantita, prezzo])
    
    print(f" File '{file_csv}' generato con successo!")
except Exception as e:
    print(f" Errore durante la creazione del file: {e}")

#----------------------------------------------------------------------------------------------------------

df = pd.read_csv("vendite.csv")

print("Prime 5 righe:")
print(df.head(5))

print("\nShape (righe, colonne):")
print(df.shape)

print("\nInfo generali:")
print(df.info())
#---------------------------------------------------------------------------------------------------------

df["Incasso"] = df["Quantità"] * df["Prezzo_unitario"]

incasso_totale = df["Incasso"].sum()


incasso_medio_negozio = df.groupby("Negozio")["Incasso"].mean()


top_prodotti = df.groupby("Prodotto")["Quantità"].sum().sort_values(ascending=False).head(3)


incasso_medio_np = df.groupby(["Negozio", "Prodotto"])["Incasso"].mean()

print("Incasso totale:", incasso_totale)
print("\nIncasso medio per negozio:\n", incasso_medio_negozio)
print("\nTop 3 prodotti più venduti:\n", top_prodotti)
print("\nIncasso medio per Negozio e Prodotto:\n", incasso_medio_np)
#---------------------------------------------------------------------------------------------------------

quantita_np = df["Quantità"].to_numpy()

media = np.mean(quantita_np)
minimo = np.min(quantita_np)
massimo = np.max(quantita_np)
dev_std = np.std(quantita_np)

percentuale_sopra_media = np.sum(quantita_np > media) / len(quantita_np) * 100

print("Media:", media)
print("Min:", minimo, "Max:", massimo)
print("Deviazione standard:", dev_std)
print("Vendite sopra la media:", percentuale_sopra_media, "%")

array_2d = df[["Quantità", "Prezzo_unitario"]].to_numpy()

incasso_numpy = array_2d[:,0] * array_2d[:,1]

verifica = np.allclose(incasso_numpy, df["Incasso"].to_numpy())
print("Incassi NumPy corretti:", verifica)
#----------------------------------------------------------------------------------------------------------

incasso_negozio = df.groupby("Negozio")["Incasso"].sum()

plt.figure()
plt.bar(incasso_negozio.index, incasso_negozio.values)
plt.title("Incasso Totale per Negozio")
plt.ylabel("€")
plt.show()

incasso_prodotto = df.groupby("Prodotto")["Incasso"].sum()

plt.figure()
plt.pie(incasso_prodotto.values, labels=incasso_prodotto.index, autopct="%1.1f%%")
plt.title("Percentuale Incassi per Prodotto")
plt.show()

df["Data"] = pd.to_datetime(df["Data"])
incasso_giornaliero = df.groupby("Data")["Incasso"].sum()

plt.figure()
plt.plot(incasso_giornaliero.index, incasso_giornaliero.values, linestyle="--", linewidth=1,marker="o")
plt.title("Andamento Giornaliero Incassi")
plt.xlabel("Data")
plt.ylabel("€")
plt.show()
#--------------------------------------------------------------------------------------------------------

categorie = {
    "Smartphone": "Informatica",
    "Laptop": "Informatica",
    "Tablet": "Informatica",
    "Smartwatch": "Elettronica",
    "TV": "Elettrodomestici",
    "Lavatrice": "Elettrodomestici",
    "Frigorifero": "Elettrodomestici"
}

df["Categoria"] = df["Prodotto"].map(categorie)

incasso_categoria = df.groupby("Categoria")["Incasso"].sum()
quantita_media_categoria = df.groupby("Categoria")["Quantità"].mean()

print("Incasso per categoria:\n", incasso_categoria)
print("Quantità media per categoria:\n", quantita_media_categoria)

df.to_csv("vendite_analizzate.csv", index=False)