class Hero:
    def __init__(self, name,hp,damege):
        self.name = name
        self.hp = hp
        self.damege = damege

    def attack(self, other):
        other.hp -= self.damege
        print(f"{self.name} атакует {other.name}")

    def is_alive(self):
        list1 = ['sdox','ne sdox']
        if self.hp > 0:
            return list1[1]
        else:
            return list1[0]
                  
class Warrwor(Hero):
    def attack(self, other):
        other.hp -= self.damege + 5
        print(f"{self.name} атакует {other.name}")

class Magic(Hero):
    def attack(self, other):
        other.hp -= self.damege + 10
        print(f"{self.name} атакует {other.name}")



hero1 = Hero('Matvej', 100, 50)
hero2 = Hero('kniga matematiki', 10000, 1000000)    

hero2.attack(hero1)

print(hero1.is_alive())