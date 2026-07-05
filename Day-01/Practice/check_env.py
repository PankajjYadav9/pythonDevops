#get the environment from user and print it 

env =input("Enter the environment")  # taking input from the user(keyboard)
print("The user input env is: ", env)

# conditional statement simple if else
# == !=  > < >= <=
if env == "prd":   # True or false
    print("Don't Deploy on friday")
elif env == "stg":  #True or False
    print("Take backup & Test well")
elif env == "test":
    print("Test is well")
else:      # False
    print("safe to deploy any day")


#Type casting = converstion of 1 data type to another
a = int(input("Enter the num 1"))
b = int(input("Enter the num 2"))
print(type(a))
print("Multiplication is:",a*b)
print("Addition is:",a+b)
print("subtraction is:",a-b)
print("divison is:",a/b)