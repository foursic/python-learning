while(True):
      
      try:
            print('Enter the integer input 1')
            input1 = int(input())
            print('Enter the integer input 2')
            input2 = int(input())
            print(f'Division result:{input1/input2}')
            break
      except ValueError:
            print('Enter valid integer')
      except ZeroDivisionError:
            print('input2 should be non-zero')
      
