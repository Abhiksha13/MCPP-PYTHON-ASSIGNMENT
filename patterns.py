for i in range(1, 11):
    print("\nMultiplication table of", i)

    for j in range(1, 11):
        print(i, "x", j, "=", i * j)


start = int(input("Enter starting range: "))
end = int(input("Enter ending range: "))
print("Prime numbers between", start, "and", end, "are:")
for i in range(start, end+1):
    if i > 1:
        for j in range(2,i):
            if i%j==0:
                break
        else:
            print(i, end=" ")
print()
