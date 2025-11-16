import random
low=1
high=3
num = random.randint(low, high)  # 1=Rock 2=Paper 3=Scissors
#print(num)
shoot = input("(R)rock, (P)paper or (S)scissors:")

if shoot == 'R':
    value = 1
elif shoot == 'P':
    value = 2
else:
    value = 3

if value==num:
    print("It's a tie")
elif (value==1 and num==3) or (value==2 and num==1) or (value==3 and num==2):
    print("You win")
else:
    print("You lose")