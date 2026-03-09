
choice = """ Enter what you want to perform
    1. Addition
    2. Subtraction
    3. Multiplication
    4. Division
"""
print(choice)

cal = int(input())
print('enter two numbers')
a,b = int(input()), int(input())

match cal:
    case 1:
        print(a+b)
    case 2:
        print(a-b)
    case 3:
        print(a*b)
    case 4:
        print(a/b)
