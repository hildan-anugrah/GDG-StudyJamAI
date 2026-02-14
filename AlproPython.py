import numpy as np


def IfSection():
    # IF STATEMENT SECTION

    Attack = int(input("Input Attack: "))

    if Attack > 2000:
        print("DPS | Zani")
    elif 1500 < Attack <= 2000: 
        print("Sub DPS | Cantarella")
    elif Attack <= 1500 and Attack > 0:
        print("Suppor | Shorekeeper")
    else:
        print("Invalid Attack Range")

    HP = 32000

    result = "Healer" if HP >= 30000 else "DPS"
    print(result)


def DataTypeCollection():
    # DATA TYPE: COLLECTION

    # nama_list = []
    # index dalam list, array, tupple dimulai dari 0

    """
    LIST & ITS METHODS
    """

    myCharcter = ["Cantarella", "Phrolova", "Shorekeeper", "Brant", "Cristophoro"]
    print(myCharcter)
    print(myCharcter[:3])

    myCharcter[4] = "Qiuyuan"
    print(myCharcter)

    CharAttack = [200, 400, 600, 800]

    print(len(CharAttack))

    CharAttack.append(1000)
    CharAttack.sort(reverse=True)
    print(CharAttack)


    """
    TUPLE & ITS METHODS
    """

    # Nama_tuple = (data1, data2)

    HpChar = (16580, 32019, 24560)
    print(len(HpChar))


    """
    DICTIONARY & ITS METHODS
    """

    """
    Nama_Dictionary = {
        'key1': 'value1',
        'key_n' : 'value_n'   
    }
    """

    CharBio = {
    'name': "Cantarella Fisalia", 
    'attack': 1850,
    'hp': 20500,
    'role': "Buffer",
    'age': 30
    }

    print(f"{CharBio['name']}")

    print(CharBio.items())


def LoopSection():

    """
    FOR LOOP
    """

    myCharcter = ["Cantarella", "Phrolova", "Shorekeeper", "Brant", "Cristophoro"]
    n = len(myCharcter)

    for Char in range(n):
        print(f"{Char + 1}: {myCharcter[Char]}")
        
    print("\n") # ngasih jarak

    # for varible_akses in range():
    #   blok kode yang lu cetak

    for i, v in enumerate(myCharcter):
        print(f"{i + 1}: {v}")
        

    myKisah = ["Cantarella", "Zani", "Shorekeeper"]
    role = ["Buffer", "DPS", "Healer"]
    attack = [1850, 2345, 1350]

    for A, B, C in zip(myKisah, role, attack):
        print(f"{A} | {B} | {C}")
        
    data = [
        (10, 20), (100, 30), (250, 50)
    ]

    for x, y in data:
        print(f"{x} | {y}")
        
        

    CharBio = {
    'name': "Cantarella Fisalia", 
    'attack': 1850,
    'hp': 20500,
    'role': "Buffer",
    'age': ""
    }

    for key, value in CharBio.items():
        print(f"{key} | {value}")
    

choose = int(input("Input An Integer (0 - 3): "))

if choose == 1:
    IfSection()
elif choose == 2:
    DataTypeCollection()
elif choose == 3:
    LoopSection()
elif choose == 0:
    print("Exit Program...")
else:
    print("Invalid Input")
    
    
    


print("CHARACTER STATS")
print("Cantarella")
print("Role: Healer/Buffer | Weapon: Recitifier")

print("CHARACTER STATS")
print("Galbrena")
print("Role: DPS | Weapon: Pistol")

Base_HP_C = 9800
Base_ATK_C = 1200
Total_HP_C = Base_HP_C*1.25 + 2500
Total_ATK_C = Base_ATK_C*1.2 + 500

Base_HP_G = 10200
Base_ATK_G = 2020
Total_HP_G = Base_HP_G * 1.25 + 2500
Total_ATK_G = Base_ATK_G * 1.2 + 500



def CharInfo(name, role, weapon):
    print("Character Info: ")
    print(f"Name: {name}")
    print(f"Role: {role} | weapon {weapon}\n")
    
CharInfo("Cantarella", "Healer/Buffer", "Rectifier")
CharInfo("Galbrena", "DPS", "Pistol")

def BuffCharacter(name, baseHP, baseATK):
    TotalHP = baseHP * 1.25 + 3000
    TotalATK = baseATK * 1.18 + 450
    print(f"Name: {name} | HP: {TotalHP} |Attack: {TotalATK}")
    
BuffCharacter("Cantarella", 12500, 800)
BuffCharacter("Galbrena", 10280, 1150)

# F = ma
# a = acceleration m/s^2
def FindAccleration(Force, mass):
    g = Force / mass
    return g

Acceleration = FindAccleration(20, 5)
print(Acceleration)

# h = 1/2 gt^2
# t = 0.5 s

H = 1/2 * Acceleration * (0.5)**2
print(f"Height: {H} m") 