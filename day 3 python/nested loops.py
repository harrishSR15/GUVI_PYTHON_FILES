for i in range(6):
    for j in range(i):
        print("*",end=" ")
    print()
r=6
for i in range(1,r):
     print(' ' * (r-i)  +  "*" *(2*i-1))
for j in range(r,1,-1):
    print(' ' * (r-j)  +  "*" *(2*j-1))
    
