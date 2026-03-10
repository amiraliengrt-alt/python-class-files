'''
class car:
    def __init__(self, brand, model, speed): # Constructor
        self.brand = brand              # attribute
        self.model = model
        self.speed = speed
    
    def drive(self):
        print(f"{self.brand} is going {self.speed} km/h {self.model}.")

# creating objects (instances)
car1 = car("Toyota", "Camry", 120) # object 1  
car2 = car("Honda", "Civic", 100) # object 2    

print(car1.brand) # toyota 
print(car2.model) # civic

class BankAccount:
    def __init__(self, owner, account_number, balance):
        self.owner = owner
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")

acc1 = BankAccount("Amir", "pkr", 1000)
acc1.deposit(500)  # Deposited 500. New balance: 1500

class animals:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def speak(self):
        print(f"{self.name} the {self.species} says hello!")

class dog(animals):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed

    def speak(self):
        print(f"{self.name} the {self.breed} barks!")

my_dog = dog("Buddy", "Golden Retriever")
my_dog.speak()  # Output: Buddy the Golden Retriever barks!
print(my_dog.name)  # Output: Buddy
print(my_dog.breed)  # Output: Golden Retriever

'''
plsmatches:
def __init__(self, franchise, title, buget, players, location):
    self.franchise = franchise
    self.title = title
    self.buget = buget
    self.players = players
    self.location = location
    print(f"{self.franchise} is playing {self.title} with a buget of {self.buget} and players {self.players} at {self.location}")
    