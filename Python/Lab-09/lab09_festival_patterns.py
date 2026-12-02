n=int(input("Enter the number of rows : "))
print(" ")
print("Pattern 1: Star Triangle")
print("-----------------------------------")

for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()
print(" ")
print("Pattern 2: Number Triange")
print("-----------------------------------")
for row in range(1,n+1):
    for col in range(1,row+1):
        print(col,end=" ")
    print()
print(" ")
print("Pattern 3: Inverted Star Triangle")
print("-----------------------------------")
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()
print(" ")
print("Pattern 4: Pyramid")
print("-----------------------------------")
for row in range(1,n+1):
    for col in range(n-row):
        print(" ",end=" ")
    for col in range(2*row-1):
        print("*",end=" ")
    print()
