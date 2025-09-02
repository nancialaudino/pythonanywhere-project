# portfolio_structures.py
from collections import namedtuple
from datetime import datetime

# Definições de estruturas
Position = namedtuple("Position", ["symbol", "quantity", "purchase_price", "purchase_date"])
Transaction = namedtuple("Transaction", ["date", "symbol", "quantity", "price", "type"])

def convertir_vers_positions(portfolio_list):
    """
    Converte uma lista de dicionários num conjunto de namedtuples Position.
    Usa as chaves: symbol, quantity, purchase_price, purchase_date
    """
    positions = []
    for item in portfolio_list:
        # Garante os tipos corretos
        symbol = item["symbol"]
        quantity = int(item["quantity"])
        purchase_price = float(item["purchase_price"])

        # Converte a data para datetime (opcional, melhora consistência)
        purchase_date = None
        if item.get("purchase_date"):
            purchase_date = datetime.strptime(item["purchase_date"], "%Y-%m-%d").date()

        position = Position(
            symbol=symbol,
            quantity=quantity,
            purchase_price=purchase_price,
            purchase_date=purchase_date
        )
        positions.append(position)

    return positions


def afficher_positions(positions):
    total = 0
    print("📊 Résumé du Portfolio (avec namedtuple)")
    print("-" * 30)
    for pos in positions:
        value = pos.quantity * pos.purchase_price
        total += value
        date_str = f" (acheté le {pos.purchase_date})" if pos.purchase_date else ""
        print(f"{pos.symbol}: {pos.quantity} actions à {pos.purchase_price:.2f}€ => {value:.2f}€{date_str}")
    print("-" * 30)
    print(f"💰 Valeur totale: {total:.2f}€")
