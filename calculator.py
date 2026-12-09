# Simple calculator

# Function to add two numbers
def add(a,b):
    return a+b

# Function to subtract two numbers
def subtract(a,b):
    return a-b

# Funtion to multiply two numbers
def multiply(a,b):
    return a*b

# Function to divide two numbers
def divide(a,b):
    if b==0:
       return "Cannot divided by zero "
    else:
       return a/b

#Main program
while True:
    print("\n         SIMPLE CALCULATOR      ")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")

    choice=int(input("enter the choice :"))

    if choice==5:
        print("Exiting the program")
        break
    
    if choice in [1,2,3,4]:
        num1=float(input("enter first number:"))
        num2=float(input("enter second number:"))

        if choice==1:
           print("Result=",add(num1,num2))

        elif choice==2:
             print("Result=",subtract(num1,num2))

        elif choice==3:
             print("Result=",multiply(num1,num2))  

        elif choice==4:
             print("Result=",divide(num1,num2))

        elif choice==5:
             print("Exiting the program")
             break

    else:
        print("Invalid choice!Please try again")




        
        

