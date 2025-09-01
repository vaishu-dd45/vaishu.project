print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************''')
print("welcome to treasure osland!")
print("your missio is find the treasure")
p=input("you'r at across road,where do you want to go?\n left or right: ")
if p=="left":
    m=input("you have come to a lake. there is an island in the middle of the lake.\ntype 'wait'for wait to the boat or type 'swim' for swimming: ")
    if m=="wait":
        n=input("you arrive in the island .there is a house with 3 doors\n one red, yellow and blue. chos one door: ")
        if n=="blue":
            print("you  won you found treasure \n congratulations! ")
        elif n=="red":
            print(" you enter a room in full of fire, you lost game over!")
        elif n=="yellow":
            print("you enter a room full of beasts, you last game over! ")
        else:
            print("invalid input!")
    else:
        print("you dead! game over")
else:
    print("you got an accident game over!")