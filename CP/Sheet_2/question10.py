A = int(input("Enter number: "))
original = A
reverse = 0
while A > 0:
    reverse = reverse * 10 + A % 10
    A //= 10
if reverse == original:
    print("Yes, Palindrome")
else:
    print("No, Not Palindrome")
