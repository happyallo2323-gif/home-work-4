import random


# --- БАЗОВИЙ КЛАС ---
class Animal:
    def __init__(self, name):
        self.name = name
        self.health = 100

    def breathe(self):
        print(f"{self.name} дихає 🌬️")


# --- КЛАС РУХУ ---
class Walker:
    def walk(self):
        print("Йде 🚶")

    def run(self):
        print("Біжить 🏃")


# --- КЛАС ПЛАВАННЯ ---
class Swimmer:
    def swim(self):
        print("Плаває 🏊")

    def dive(self):
        print("Ниряє 🤿")


# --- ГОЛОВНИЙ КЛАС ---
class SuperPet(Animal, Walker, Swimmer):
    def __init__(self, name, type_pet):
        super().__init__(name)
        self.type = type_pet
        self.energy = 100
        self.hunger = 50
        self.alive = True

    def eat(self):
        if not self.alive:
            return
        print(f"{self.name} їсть 🍖")
        self.hunger -= 20
        self.health += 5

    def play(self):
        if not self.alive:
            return
        print(f"{self.name} грається 🎾")
        self.energy -= 10
        self.hunger += 10

    def live_cycle(self):
        if not self.alive:
            return

        self.hunger += random.randint(5, 15)
        self.energy -= random.randint(5, 10)
        self.health -= random.randint(1, 5)

        event = random.choice(["ok", "ill"])

        if event == "ill":
            print(f"{self.name} захворів 🤒")
            self.health -= 10

        if self.hunger >= 100 or self.health <= 0:
            print(f"{self.name} помер 💀")
            self.alive = False

        self.limit_stats()

    def limit_stats(self):
        self.hunger = min(max(self.hunger, 0), 100)
        self.energy = min(max(self.energy, 0), 100)
        self.health = min(max(self.health, 0), 100)

    def status(self):
        print(f"\n--- {self.name} ---")
        print(f"Тип: {self.type}")
        print(f"Здоров'я: {self.health}")
        print(f"Енергія: {self.energy}")
        print(f"Голод: {self.hunger}")
        print(f"Стан: {'Живий' if self.alive else 'Мертвий'}")


# --- ВЛАСНИК ---
class Owner:
    def __init__(self, name):
        self.name = name
        self.pet = None

    def adopt_pet(self, pet):
        self.pet = pet
        print(f"{self.name} взяв {pet.name} 🐾")

    def feed_pet(self):
        if self.pet:
            self.pet.eat()

    def play_with_pet(self):
        if self.pet:
            self.pet.play()

    def walk_pet(self):
        if self.pet:
            self.pet.walk()

    def swim_with_pet(self):
        if self.pet:
            self.pet.swim()


# --- ЗАПУСК ---
pet_name = input("Ім'я тваринки: ")
pet_type = input("Тип (кіт/собака): ")
owner_name = input("Ім'я власника: ")

pet = SuperPet(pet_name, pet_type)
owner = Owner(owner_name)

owner.adopt_pet(pet)

while pet.alive:
    pet.status()

    print("\n1 - Годувати")
    print("2 - Гратись")
    print("3 - Гуляти")
    print("4 - Плавати")
    print("0 - Вийти")

    choice = input("Ваш вибір: ")

    if choice == "1":
        owner.feed_pet()
    elif choice == "2":
        owner.play_with_pet()
    elif choice == "3":
        owner.walk_pet()
    elif choice == "4":
        owner.swim_with_pet()
    elif choice == "0":
        break

    pet.live_cycle()

print("Гра завершена 💀")