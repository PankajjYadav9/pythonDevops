num = int(input("Enter the number you want the table for = "))
#string formatting "f"

name = input("Enter your name =")

for i in range(1,11):
    print(f"{num} * {i} = {num*i}")
