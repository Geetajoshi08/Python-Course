a = int (input("Enter base value : "))
b = int(input("Enter exponent value : "))
ex = 1
for i in range (1,b+1):
    ex = ex * a
print(f"{a} raise to the power {b}  : {ex}")
