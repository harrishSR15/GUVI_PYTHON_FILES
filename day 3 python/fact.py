def fact(n):
    if n ==1:
        return n
    else:
        return n * fact(n-1)
print(fact(5))

def apple(s):
    print(s[::-1])
s="APPLE"
apple(s)
#=========================================================
def radius(r):
    k=3.14*r**2
    print(k)
r=int(input("enter the radius:"))
radius(r)
#=========================================================:
def num(n):

    if n%2==0:
        print("even")
    else:
        print("odd")
n=int(input("enter the number"))
num(n)
