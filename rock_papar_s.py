import random
rock='''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

'''
paper='''
   _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
'''

scissor='''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

'''

item=[rock,paper,scissor]
user=(int(input("enter 0 if you choose rock ,if you choose paper enter 1 or enter 2 for scissor:\n" )))
print(item[user])
computer=random.randint(0,2)
print("computer choice:")
print(item[computer])
if user>=3 or user<0:
    print("you eneter invalid no.")
elif user==0 and computer==2:
    print("you win")
elif computer==0 and user==2:
    print("you lose")
elif computer<user:
    print("you win")
elif computer>user:
    print("you lose")
else:
    print("game draw")