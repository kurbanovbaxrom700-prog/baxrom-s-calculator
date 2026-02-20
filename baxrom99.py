import json
import os
from datetime import datetime

DATA_FILE = "bank_data.json"

# ==============================
# Fayl mavjud bo'lmasa yaratish
# ==============================

def initialize_data():
    if not os.path.exists(DATA_FILE):
        data = {
            "users": {
                "admin": {
                    "password": "admin123",
                    "balance": 0,
                    "history": []
                },
                "ali": {
                    "password": "1234",
                    "balance": 100000,
                    "history": []
                }
            }
        }
        save_data(data)


def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ==============================
# Login
# ==============================

def login():
    data = load_data()
    username = input("Login: ")
    password = input("Parol: ")

    if username in data["users"]:
        if data["users"][username]["password"] == password:
            print("\n✅ Muvaffaqiyatli kirildi!\n")
            return username
        else:
            print("❌ Parol noto‘g‘ri!")
    else:
        print("❌ Foydalanuvchi topilmadi!")

    return None


# ==============================
# Asosiy funksiyalar
# ==============================

def check_balance(user):
    data = load_data()
    print(f"\n💰 Balansingiz: {data['users'][user]['balance']} so'm\n")


def deposit(user):
    data = load_data()
    amount = float(input("Qancha pul qo‘shmoqchisiz: "))

    if amount > 0:
        data["users"][user]["balance"] += amount
        data["users"][user]["history"].append(
            f"{datetime.now()} - {amount} so'm qo‘shildi"
        )
        save_data(data)
        print("✅ Pul qo‘shildi!")
    else:
        print("❌ Noto‘g‘ri summa!")


def withdraw(user):
    data = load_data()
    amount = float(input("Qancha pul yechmoqchisiz: "))

    if 0 < amount <= data["users"][user]["balance"]:
        data["users"][user]["balance"] -= amount
        data["users"][user]["history"].append(
            f"{datetime.now()} - {amount} so'm yechildi"
        )
        save_data(data)
        print("✅ Pul yechildi!")
    else:
        print("❌ Yetarli mablag‘ yo‘q!")


def transfer(user):
    data = load_data()
    target = input("Qaysi foydalanuvchiga o'tkazmoqchisiz: ")

    if target not in data["users"]:
        print("❌ Bunday foydalanuvchi yo‘q!")
        return

    amount = float(input("Summa: "))

    if 0 < amount <= data["users"][user]["balance"]:
        data["users"][user]["balance"] -= amount
        data["users"][target]["balance"] += amount

        data["users"][user]["history"].append(
            f"{datetime.now()} - {amount} so'm {target} ga o'tkazildi"
        )
        data["users"][target]["history"].append(
            f"{datetime.now()} - {amount} so'm {user} dan olindi"
        )

        save_data(data)
        print("✅ O‘tkazma muvaffaqiyatli!")
    else:
        print("❌ Mablag‘ yetarli emas!")


def show_history(user):
    data = load_data()
    print("\n📜 Tranzaksiya tarixi:")
    for item in data["users"][user]["history"]:
        print(item)
    print()


# ==============================
# Admin panel
# ==============================

def admin_panel():
    data = load_data()
    print("\n=== ADMIN PANEL ===")
    for user in data["users"]:
        print(f"{user} | Balans: {data['users'][user]['balance']}")


# ==============================
# Asosiy Menu
# ==============================

def main():
    initialize_data()

    while True:
        user = login()
        if user:
            break

    while True:
        print("""
1. Balansni ko‘rish
2. Pul qo‘shish
3. Pul yechish
4. Pul o‘tkazish
5. Tranzaksiya tarixi
6. Admin panel
0. Chiqish
""")

        choice = input("Tanlang: ")

        if choice == "1":
            check_balance(user)
        elif choice == "2":
            deposit(user)
        elif choice == "3":
            withdraw(user)
        elif choice == "4":
            transfer(user)
        elif choice == "5":
            show_history(user)
        elif choice == "6" and user == "admin":
            admin_panel()
        elif choice == "0":
            print("👋 Dastur tugadi")
            break
        else:
            print("❌ Noto‘g‘ri tanlov!")


if __name__ == "__main__":
    main()