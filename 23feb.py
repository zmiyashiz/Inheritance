# class Warrior:

#     def __init__(self, name, health):
#         self.name = name
#         self.health = health
        
#     def attack(self):
#         print(f"warrior attacks!")
        
    

# class Mage:
#     def __init__(self, name, health):
#         self.name = name
#         self.health = health
        
#     def attack(self):
#         print(f"mage attacks!")

# class Hunter:
#     def __init__(self, name, health,):
#         self.name = name
#         self.health = health

#     def attack(self):
#         print(f"hunter attacks!")
        

# class Druid:
#     def __init__(self, name, health):
#         self.name = name
#         self.health = health

#     def attack(self):
#         print(f"druid attacks!")


# warrior1 = Warrior("Bob", 100)
# mage1 = Mage("Kaba", 100)
# hunter1 = Hunter("Viva", 100)
# druid1 = Druid("Grut", 120) 



class Character:   #PARENT CLASS
    def __init__(self, name, health):
        self.name = name
        self.health = health
    def Jump(self):
        print("Jump")

class Warrior(Character): #CHILD CLASS 
    def attack(self):
        print("Warrior swings a sword!")


class Mage(Character):
    def attack(self):
        print("Mage casts a spell! ")


class Hunter(Character):
    def attack(self):
        print("Hunter shoots!")


class Druid(Character):
    def attack(self):
        print("Druid attacks")
        


w = Warrior("Vivo", 100)
m = Mage("Nima", 100)
h = Hunter("Tuma", 100)
d = Druid("Grutik", 120)

#checking parent function for every child!
w.Jump()
m.Jump()
h.Jump()
d.Jump()