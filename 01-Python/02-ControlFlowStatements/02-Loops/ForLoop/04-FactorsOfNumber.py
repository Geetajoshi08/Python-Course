# Factors of a number ...
a = int (input("Enter a number to find its factors : "))
for i in range (1,a+1):
    if a % i == 0:
        print (i)

# Sum of factors of a number ...
b = int (input("Enter a number to find its factors sum : "))
sum = 0
for i in range (1,b+1):
    if b % i == 0:
        sum = sum + i
print(f"Sum of factors of the number is :{sum} " )