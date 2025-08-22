def numberOfBits(n):
    ones = 0
    Zeroes = 0
    while (n):
        if (n & 1 == 1):
            ones += 1
        else:
            Zeroes += 1
        n >>= 1
    print("Number of ones =", ones, "umber of Zeroes", Zeroes)
number = int(input("Enter a number:"))
numberOfBits(number)