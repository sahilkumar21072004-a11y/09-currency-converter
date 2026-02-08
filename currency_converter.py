import requests

print("💱 CURRENCY CONVERTER 💱\n")

base = input("Enter base currency (e.g., USD, INR, EUR): ").upper()
target = input("Enter target currency: ").upper()
amount = float(input("Enter amount to convert: "))

url = f"https://api.exchangerate-api.com/v4/latest/{base}"

try:
    response = requests.get(url)
    data = response.json()

    if target in data["rates"]:
        rate = data["rates"][target]
        converted = amount * rate

        print(f"\n✅ Conversion Result:")
        print(f"{amount} {base} = {converted:.2f} {target}")
    else:
        print("❌ Invalid target currency code.")

except Exception as e:
    print("⚠ Error fetching exchange rates.")
    print(e)