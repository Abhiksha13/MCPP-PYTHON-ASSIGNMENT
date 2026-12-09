import mymath
while True:
    print("/n------MYMATH MODULE------")
    print("1. Factorial")
    print("2. Prime Number")
    print("3. Reverse Number")
    print('4.Exit')
    n=int(input('Enter the number:'))
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Factorial =", mymath.factorial(n))

    elif choice == 2:
        if mymath.is_prime(n):
           print("Prime Number")
        else:
           print("Not a Prime Number")

    elif choice == 3:
        print("Reverse =", mymath.reverse_number(n))

    else:
         print("Invalid Choice")
