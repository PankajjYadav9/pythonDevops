
#ek kaam karo, 2 number input lelo
#sum print kara do
#indented block / indentation

def sum_of_num(): #function definition
    num1 = int(input("Enter num 1: ")) #steps
    num2 =int(input("Enter num 2: "))  #steps

    sum = num1 + num2 #step
    print(sum) #step

sum_of_num()  #calling the function

env = input("Enter the environment") #taking input from user

print("The user input env is :" ,env)

if env == "prd":
    sum_of_num()