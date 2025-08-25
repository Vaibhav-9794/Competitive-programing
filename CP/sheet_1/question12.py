angle1 = int(input("Enter a First angle: "))
angle2 = int(input("Enter a Second angle: "))
angle3 = int(input("Enter a Third angle: "))

validity = angle1 + angle2 + angle3

if (validity == 180):
    print("Yes, it's a triangle")
else:
    print("No, it's not a triangle")