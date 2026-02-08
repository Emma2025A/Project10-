# Variations of triangles
print("Which triangle do you like more?")
# Enters 1 or 2 and makes a shape out of that number.
for i in range (10):
    for j in range (1, i + 1):
        print(j, end=" ")
    print()
print("\nOr")
num = 1
for i in range (10):
    for j in range (1, i + 1):
        print(num, end=" ")
        num += 1
    print()
ans = int(input("Enter 1 or 2 for which triangle you like more!"))
if ans == 1:
    print("You like the first pattern more.")
    for i in range (1, 5, 1):
        for j in range (i):
            print("1", end=" ")
        print()
elif ans == 2:
    print("You like the second pattern more.")
    for i in range (1, 5, 1):
        for j in range (i):
            print("2", end=" ")
        print()
else:
    print("Your number is cheeks!")
print("Nice job! You have watched my patterns come alive!\n \t Could you make a pattern?")