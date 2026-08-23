r = int(input("Enter the total marks of given subjects: "))
a = int(input("Marks of Maths: "))
b = int(input("Marks of English: "))
c = int(input("Marks of Computer Programming: "))
d = int(input("Marks of Social Science: "))
e = int(input("Marks of Hindi: "))

avg = (a + b + c + d + e) / 5
percentage = (avg / r) * 100

print("The total percentage is:", percentage)

if percentage < 40:
    print("Fail")
elif percentage >= 40 and percentage < 65:
    print("II Class")
elif percentage >= 65 and percentage < 75:
    print("I Class")
elif percentage >= 75:
    print("Distinction")
else:
    print("Outstanding")