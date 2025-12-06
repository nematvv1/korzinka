class User:
    def __init__(self, name, age, money=0, password=None, is_admin=False):
        self.name = name
        self.age = age
        self.money = money
        self.password = password
        self.cart = {}
        self.is_admin = is_admin
        self.purchase_history = []

    def __str__(self):
        return f"Ismi:{self.name}, Yoshi:{self.age}, Puli:{self.money} so'm"

    def edit(self):
        print("""1. Name \n 2. Age \n 3. Money \n 4. Password

        """)
        tanlov = input("Tanlov: ")
        if tanlov == "1":
            self.name = input("Yangi ism: ")
        elif tanlov == "2":
            try:
                self.age = int(input("Yangi yosh: "))
            except:
                print("Yosh raqam bo‘lishi kerak!")
        elif tanlov == "3":
            try:
                self.money = int(input("Yangi balans: "))
            except:
                print("Balans raqam bo‘lishi kerak!")
        elif tanlov == "4":
            self.password = input("Yangi parol: ")

        else:
            print("Xato tanlov!")


class Product:
    def __init__(self, name, price, amount):
        self.name = name.lower()
        self.price = int(price)
        self.amount = float(amount)
        self.limit = 200

    def __str__(self):
        return f"Maxsulot nomi:{self.name}, narxi: {self.price} so'm, Miqdori {self.amount} kg"


class Market:
    def __init__(self):
        self.users = []
        self.products = []
        self.kassa = 0

    def login(self):
        name = input("Name: ")
        password = input("Password: ")
        for u in self.users:
            if u.name == name and u.password == password:
                return u
        return None

    def view_all_users(self):
        count = 0
        print("\n--- Barcha foydalanuvchilar ---")
        for u in self.users:
            if not u.is_admin:
                count += 1
                print(f"{count}.Ismi: {u.name}, Yoshi: {u.age}")
        if count == 0:
            print("Hali foydalanuvchi yo'q")

    def create_user_account(self):
        print("\n--- Yangi akkaunt yaratish ---")
        name = input("Name: ")
        age = int(input("Age: "))
        password = input("Parol: ")
        money = int(input("Boshlang‘ich balans: "))
        u = User(name, age, money, password)
        self.users.append(u)
        print("Akkaunt yaratildi!")

    def add_product(self):
        name = input("Mahsulot nomi: ").lower()
        price = int(input("Narxi (1 kg): "))
        amount = float(input("Necha kg qo‘shasiz: "))

        for p in self.products:
            if p.name == name:
                if p.amount + amount > p.limit:
                    print("Limit 200 kg oshib ketadi!")
                    return
                p.amount += amount
                p.price = price
                print("Mavjud mahsulotga qo‘shildi!")
                return

        if amount > 200:
            print("Limit 200 kg!")
            return

        self.products.append(Product(name, price, amount))
        print("Mahsulot qo‘shildi!")

    def view_products(self):
        if len(self.products) == 0:
            print("Mahsulot yo‘q!")
            return
        for i, p in enumerate(self.products, 1):
            print(f"{i}. {p}")

    def edit_product(self):
        self.view_products()
        index = int(input("Tanlang: ")) - 1
        if index < 0 or index >= len(self.products):
            print("Xato tanlov!")
            return

        p = self.products[index]
        print(""" 1. Narxni o‘zgartirish \n 2. Miqdor qo‘shish \n 0. Orqaga
        """)
        tanlov = input("Tanlov: ")
        if tanlov == "1":
            p.price = int(input("Yangi narx: "))
            print("Narx yangilandi!")
        elif tanlov == "2":
            amt = float(input("Necha kg qo‘shiladi: "))
            if p.amount + amt > p.limit:
                print("Limit oshadi!")
                return
            p.amount += amt
            print("Miqdor yangilandi!")
        elif tanlov == "0":
            return
        else:
            print("Xato tanlov!")

    def user_view_products(self):
        print("\n--- Mahsulotlar ---")
        self.view_products()

    def add_to_cart(self, user):
        while True:
            self.user_view_products()
            name = input("Mahsulot nomi (0 = chiqish): ").lower()
            if name == "0":
                break

            product = None
            for p in self.products:
                if p.name == name:
                    product = p
                    break
            if product is None:
                print("Mahsulot topilmadi!\n")
                continue

            try:
                kg = float(input("Necha kg olasiz: "))
            except:
                print("Iltimos, raqam kiriting!\n")
                continue

            if kg <= 0:
                print("Miqdor 0 dan katta bo‘lsin!\n")
                continue
            if kg > product.amount:
                print(f"Dokonda faqat {product.amount} kg bor!\n")
                continue

            product.amount -= kg
            if name in user.cart:
                user.cart[name] += kg
            else:
                user.cart[name] = kg

            print("Savatchaga qo‘shildi!\n")

    def remove_from_cart(self, user):
        if len(user.cart) == 0:
            print("Savat bo‘sh!")
            return

        print("\n--- Savatchadagi mahsulotlar ---")
        for n, k in user.cart.items():
            print(f"{n} - {k} kg")

        name = input("Qaysi mahsulotni o'chirasiz? (0 = chiqish): ").lower()
        if name == "0":
            return
        if name not in user.cart:
            print("Bu mahsulot savatda yo‘q!")
            return

        try:
            kg = float(input("Necha kg o‘chirasiz: "))
        except:
            print("Xato kg!")
            return

        if kg <= 0 or kg > user.cart[name]:
            print("Xato miqdor!")
            return

        for p in self.products:
            if p.name == name:
                p.amount += kg
                break

        user.cart[name] -= kg
        if user.cart[name] == 0:
            del user.cart[name]

        print("Savatchadan o‘chirildi!")

    def buy(self, user):
        global product
        if len(user.cart) == 0:
            print("Savat bo‘sh!")
            return

        total = 0
        print("\n--- Savat ---")
        for name, kg in user.cart.items():
            product = None
            for p in self.products:
                if p.name == name:
                    product = p
                    break
            if not product:
                print(f"{name} Maxsulot topilmadi.")
                continue
            total += product.price * kg
            print(f"{name}: {kg} kg = {product.price * kg} so'm")

        print(f"Umumiy: {total} so'm")
        if user.money < total:
            print("Pul yetmaydi!")
            return

        tanlov = input("Sotib olasizmi?\n 1=Ha \n 2=Yo‘q: ")
        if tanlov == "1":
            user.money -= total
            self.kassa += total
            for name, kg in user.cart.items():
                for p in self.products:
                    if p.name == name:
                        p.amount -= kg
                        break
                user.purchase_history.append({
                    "product": name,
                    "quantity": kg,
                    "price": product.price * kg
                })
            user.cart.clear()
            print("Xarid amalga oshdi!")
        else:
            print("Bekor qilindi!")

    def view_user_history(self, user):
        if len(user.purchase_history) == 0:
            print(f"{user.name} hali hech narsa sotib olmadi.")
            return
        print(f"\n--- {user.name} ning Savdo tarixi ---")
        for i, item in enumerate(user.purchase_history, 1):
            print(f"{i}. {item['product']} - {item['quantity']} kg - {item['price']} so'm")

    def view_all_users_history(self):
        any_history = False
        for u in self.users:
            if len(u.purchase_history) > 0:
                any_history = True
                print(f"\n--- {u.name} ning Savdo tarixi ---")
                for i, item in enumerate(u.purchase_history, 1):
                    print(f"{i}. {item['product']}  {item['quantity']} kg - {item['price']} so'm")
        if not any_history:
            print("Hali hech kim xarid qilmagan.")


def admin_panel(market, user):
    while True:
        print(""" --- Admin Panel --- \n 1. Mahsulot qo‘shish \n 2. Mahsulotlar \n 3. Mahsulot tahrirlash \n 4. Kassani ko‘rish \n 5. Xaridorlar tarixi \n 6. Barcha foydalanuvchilar \n 0. Chiqish
        """)
        tanlov = input("Tanlov: ")
        if tanlov == "1":
            market.add_product()
        elif tanlov == "2":
            market.view_products()
        elif tanlov == "3":
            market.edit_product()
        elif tanlov == "4":
            print(f"Kassa: {market.kassa} so‘m")
        elif tanlov == "5":
            market.view_all_users_history()
        elif tanlov == "6":
            market.view_all_users()
        elif tanlov == "0":
            break
        else:
            print("Xato tanlov!")


def user_panel(market, user):
    while True:
        print(f""" --- User Panel ({user.name}) --- \n Balans: {user.money} so‘m \n 1. Profilni tahrirlash \n 2. Mahsulotlar \n 3. Savatchaga qo‘shish \n 4. Sotib olish \n 5. Savdo tarixi \n 6. Pul qoshish \n 7. Savatdan ochirish \n 0. Chiqish

        """)
        tanlov = input("Tanlov: ")
        if tanlov == "1":
            user.edit()
        elif tanlov == "2":
            market.user_view_products()
        elif tanlov == "3":
            market.add_to_cart(user)
        elif tanlov == "4":
            market.buy(user)
        elif tanlov == "5":
            market.view_user_history(user)
        elif tanlov == "6":
            add_user_money(user)
        elif tanlov == "7":
            market.remove_from_cart(user)
        elif tanlov == "0":
            break
        else:
            print("Xato tanlov!")


def add_user_money(user):
    print(f"Hozirgi balansingiz: {user.money} so'm")
    try:
        amount = int(input("Qancha pul qo‘shmoqchisiz? "))
        if amount <= 0:
            print("Iltimos, musbat raqam kiriting!")
            return
        user.money += amount
        print(f"{amount} so'm qo‘shildi. Hozirgi balans: {user.money} so'm")
    except:
        print("Iltimos, raqam kiriting!")


def main_menu():
    market = Market()

    admin = User("admin", 30, 0, "0000", True)
    market.users.append(admin)

    u1 = User("user1", 22, 100000, "0000")
    u2 = User("user2", 20, 50000, "0000")
    market.users.extend([u1, u2])

    market.products.append(Product("olma", 10000, 10))
    market.products.append(Product("kartoshka", 4000, 20))

    while True:
        print(""" 1. Admin sifatida kirish \n 2. User sifatida kirish \n 3. User akkaunt yaratish \n 0. Chiqish
        """)
        tanlov = input("Tanlov: ")
        if tanlov == "1":
            u = market.login()
            if not u:
                print("Login yoki parol xato!")
            elif not u.is_admin:
                print("Bu admin emas!")
            else:
                admin_panel(market, u)
        elif tanlov == "2":
            u = market.login()
            if not u:
                print("Login xato!")
            elif u.is_admin:
                print("Admin user bo‘limidan kira olmaydi!")
            else:
                user_panel(market, u)
        elif tanlov == "3":
            market.create_user_account()
        elif tanlov == "0":
            print("Dastur tugadi.")
            break
        else:
            print("Xato tanlov!")


main_menu()
