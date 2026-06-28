# Python program to check prime number

num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is not a Prime Number.")
            break
    else:
        print(f"{num} is a Prime Number.")
else:
    print(f"{num} is not a Prime Number.")