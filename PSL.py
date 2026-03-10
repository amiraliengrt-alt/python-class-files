class PSL:
    def __init__(self, name):
        self.name = name
        self.franchise = []
        self.players = []
    def add_franchise(self, franchise):
        self.franchise.append(franchise)
    def add_player(self, player):
        self.players.append(player)
class Franchise:
    def __init__(self, name, city):
        self.name = name
        self.city = city
        self.players = []
    def add_player(self, player):
        self.players.append(player)
class Player:
    def __init__(self, name, age, team):
        self.name = name
        self.age = age
        self.team = team
PSL = PSL("Pakistan Super League")
franchise1 = Franchise("Queeta Gladitors", "Queeta")
franchise2 = Franchise("Karachi Kings", "Karachi")
franchise3 = Franchise("Lahore Qalandars", "Lahore")                         
PSL.add_franchise(franchise1)
PSL.add_franchise(franchise2)
PSL.add_franchise(franchise3)
player1 = Player("Babar Azam", 28, "Karachi Kings")
player2 = Player("Shoaib Malik", 39, "Karachi Kings")   
player3 = Player("Sohail Akhtar", 30, "Queeta Gladitors")
PSL.add_player(player1)
PSL.add_player(player2)
PSL.add_player(player3)

print("PSL Name:", PSL.name)
print("Franchises:")        
print("1.", franchise1.name, "-", franchise1.city)
print("2.", franchise2.name, "-", franchise2.city)
print("3.", franchise3.name, "-", franchise3.city)
print("Players:")
print("1.", player1.name, "-", player1.age, "years old -", player1.team)
print("2.", player2.name, "-", player2.age, "years old -", player2.team)
print("3.", player3.name, "-", player3.age, "years old -", player3.team)
