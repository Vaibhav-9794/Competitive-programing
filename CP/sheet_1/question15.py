user = int(input("Enter your marks: "))

if(user >=85):
    print("A+")
elif(user > 65 and user < 85):
    print("A")
elif(user > 45 and user < 65):
    print("B")
elif(user > 25 and user < 45):
    print("C")
elif(user <= 25):
    print("D")
else:
    print("Enter a valid number")