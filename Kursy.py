import requests
import json
from datetime import datetime
#import webbrowser odpali mi aplikacje na stronie internetowej(bez tego w konsoli)



#walidacja
def getRates():
    response = requests.get("https://api.nbp.pl/api/exchangerates/tables/A/?format=json")
    if response.status_code != 200:
        print(f"error: {response.status_code}")
        return None
    return response.json()

def show_all_rates(data):
    table = data[0]
    print(f"Tabela: {table['no']}")
    print("=" * 45)

    for rate in table['rates']:
        print(f"  {rate['code']}  |  {rate['mid']:>8.4f} PLN  |  {rate['currency']}")

def find_currency(data, code):
    for rate in data[0]['rates']:
        if rate['code'] == code.upper():
            return rate
    return None


def calculate(data):
    code = input("Podaj kod waluty (USD,PLN): ")
    currency = find_currency(data, code)
    if not currency:
        print("Nie podano waluty")
        return
    amount = float(input(f"Podaj kwote waluty (USD,PLN): {code} "))
    result = amount * currency['mid']
    print(f"{amount} {code} = {result:.2f} PLN")
    print(f"  Kurs: 1 {code} = {currency['mid']} PLN")

def convert_currency(data):
    """Przelicznik waluta → waluta"""
    # waluta źródłowa
    from_code = input("Z jakiej waluty? (np. USD): ").upper()
    from_currency = find_currency(data, from_code)

    if not from_currency:
        print(f"Nie znaleziono: {from_code}")
        return

    # waluta docelowa
    to_code = input("Na jaką walutę? (np. EUR): ").upper()
    to_currency = find_currency(data, to_code)

    if not to_currency:
        print(f"Nie znaleziono: {to_code}")
        return

    # kwota
    amount = float(input(f"Podaj kwotę w {from_code}: "))

    # przeliczenie: USD → PLN → EUR
    # 1 USD = 3.95 PLN, 1 EUR = 4.28 PLN
    # więc 1 USD = 3.95 / 4.28 EUR
    rate = from_currency['mid'] / to_currency['mid']
    result = amount * rate

    print(f"\n  {amount} {from_code} = {result:.2f} {to_code}")
    print(f"  Kurs: 1 {from_code} = {rate:.4f} {to_code}")

def main():
    print("=" * 45)
    print("Kursy walut NBP")
    print("=" * 45)

    data = getRates()
    if not data:
        return

    while True:
        print("Menu")
        print("1.Wszystkie kursy")
        print("2.Waluta na PLN")
        print("3.Waluta na walute")
        print("4.Wyjscie")

        choice = input("Wybierz numer: ")
        if choice == "1":
            show_all_rates(data)
        elif choice == "2":
            calculate(data)
        elif choice == "3":
            convert_currency(data)
        elif choice == "4":
            print("Narka")
            break
        else:
            print("Nieprawidlowa opcja")

main()





