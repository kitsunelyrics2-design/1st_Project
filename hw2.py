# while loop
# number=0

# while number<11:
#     print(number)
#     number+=1

# import random

# secret = random.randint(1, 10)
# guess = int(input("Guess a number (1-10): "))
# # while True:
#     guess = int(input("Guess a number (1-10): "))

#     if guess == secret:
#         print("You win!")
#         break
#     elif guess < secret:
#         print("Too low!")
#     else:
#         print("Too high!")

# while secret != guess:
#     if guess > secret:
#         print('Too high')
#     elif guess < secret:
#         print("Too low")
#     guess=int(input("Guess a new number (1,10): "))
# print('You win')
# # # # # # # # # # # # # # 
tst = [8, 6, -4, 2, -1]

for index, value in enumerate(tst):
    if value < 0:
        break
    print(index, value)

# # # # # # # # # while loop
number=0

while number<11:
    print(number)
    number+=1

import random

# secret = random.randint(1, 10)
# guess = int(input("Guess a number (1-10): "))
# while True:
#     guess = int(input("Guess a number (1-10): "))

#     if guess == secret:
#         print("You win!")
#         break
#     elif guess < secret:
#         print("Too low!")
#     else:
#         print("Too high!")

# while secret != guess:
#     if guess > secret:
#         print('Too high')
#     elif guess < secret:
#         print("Too low")
#     guess=int(input("Guess a new number (1,10): "))
# print('You win')
