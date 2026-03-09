
# Input: 6
# Output: 0 1 1 2 3 5

i=0
for j in range(1,6):
    print(i , j)
    i , j = j , j+i
