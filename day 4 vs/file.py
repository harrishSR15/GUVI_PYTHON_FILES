n=[1,2,3,40]
print(n)
p=list(filter(lambda x:x%2==0,n))
print(p)
r=12

for j in range(r,1,-1):
    print(' ' * (r-j)  +  "*" *(2*j-1))