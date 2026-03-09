import random

random_num = random.randint(1, 10)
print(f'guess random number between 1-100 ')
limit = 5
while (limit>0):
    
    if (limit == 1):
        print('last guess')
    
    guess = int(input('Enter the guessed number: '))
    limit = limit-1
    if guess < random_num:
        print('guessed number less than number')
    elif guess > random_num:
        print('guessed number more than number')
    else:
        print('you guessed right')
        break
    