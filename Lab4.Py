format_price = lambda price: f"{price:.2f}грн"

catalog = {
    1: {"name": "Мишка", "price": 450, "stock": 5},
    2: {"name": "Клавіатура", "price": 1200, "stock": 3},
    3: {"name": "Навушники", "price": 850.5, "stock": 4},
}

cart = {}
ADMIN_PASS = "admin123"


def show_catalog():
    print("\n--- Каталог товарів ---")
    for item_id, item in catalog.items():
        print(f"{item_id}. {item['name']} — {format_price(item['price'])} (в наявності: {item['stock']})")


def add_to_cart():
    show_catalog()
    item_id = int(input("Введіть ID товару: "))
    qty = int(input("Кількість: "))
    if item_id in catalog and qty > 0 and catalog[item_id]["stock"] >= qty:
        cart[item_id] = cart.get(item_id, 0) + qty
        print("Товар додано в кошик.")
    else:
        print("Невірний ID або недостатньо товару на складі.")


def remove_from_cart():
    if not cart:
        print("\nКошик порожній.")
        return
    print("\n--- Ваш кошик ---")
    for item_id, qty in cart.items():
        print(f"{item_id}. {catalog[item_id]['name']} x {qty}")
    item_id = int(input("Введіть ID товару для видалення: "))
    if item_id in cart:
        del cart[item_id]
        print("Товар видалено з кошика.")
    else:
        print("Такого товару немає в кошику.")


def buy_cart():
    if not cart:
        print("\nКошик порожній.")
        return
    total = 0
    for item_id, qty in cart.items():
        if catalog[item_id]["stock"] < qty:
            print(f"Недостатньо товару: {catalog[item_id]['name']}")
            return
    for item_id, qty in cart.items():
        catalog[item_id]["stock"] -= qty
        total += catalog[item_id]["price"] * qty
    cart.clear()
    print(f"\nПокупка успішна! До сплати: {format_price(total)}")


def admin_view():
    password = input("Пароль адміністратора: ")
    if password == ADMIN_PASS:
        print("\n--- Залишки на складі ---")
        for item in catalog.values():
            print(f"{item['name']}: {item['stock']} шт. ({format_price(item['price'])})")
    else:
        print("Невірний пароль!")


while True:
    print("\n1. Переглянути каталог")
    print("2. Додати в кошик")
    print("3. Видалити з кошика")
    print("4. Купити товари з кошика")
    print("5. Вхід для адміністратора (залишки)")
    print("0. Вихід")

    choice = input("Оберіть дію: ")
    if choice == "1":
        show_catalog()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        remove_from_cart()
    elif choice == "4":
        buy_cart()
    elif choice == "5":
        admin_view()
    elif choice == "0":
        print("До побачення!")
        break
    else:
        print("Невірний вибір!")
