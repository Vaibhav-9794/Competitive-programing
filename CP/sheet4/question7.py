# Ques 7: 
# n = 5 
# * * * * * 
# * * 
# * * 
# * * 
# * * * * * 

n = 5
for i in range(1, n+1):
    if i == 1 or i == n:
        for j in range(n):
            print("*", end=" ")
    else:
        for j in range(2):
            print("*", end=" ")
    print()
