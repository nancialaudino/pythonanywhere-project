import csv
import json

def lire_portfolio_csv(nom_fichier):
    """Charge un portfolio depuis un fichier CSV et retourne une liste de dictionnaires"""
    portfolio = []
    with open(nom_fichier, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Ajustado para os nomes reais das colunas
            portfolio.append({
                "symbol": row["symbol"],
                "quantity": int(row["quantity"]),
                "purchase_price": float(row["purchase_price"])
            })
    return portfolio


def lire_portfolio_json(nom_fichier):
    """Charge un portfolio depuis un fichier JSON"""
    with open(nom_fichier, 'r', encoding='utf-8') as jsonfile:
        data = json.load(jsonfile)
        return data["positions"]  # lista de posições já no formato correto


def afficher_portfolio(portfolio):
    """Affiche un résumé lisible du portfolio"""
    total_value = 0
    print("📊 Résumé du Portfolio")
    print("-" * 30)
    for position in portfolio:
        value = position["quantity"] * position["purchase_price"]
        total_value += value
        print(f"{position['symbol']}: {position['quantity']} actions à {position['purchase_price']}€ => {value}€")
    print("-" * 30)
    print(f"💰 Valeur totale: {total_value}€")


def sauvegarder_portfolio(portfolio, nom_fichier):
    """Sauvegarde le portfolio dans un fichier JSON"""
    with open(nom_fichier, 'w', encoding='utf-8') as jsonfile:
        json.dump({"positions": portfolio}, jsonfile, indent=4)
