lst=[1,2,3,4,5]
for i in lst:
    if i ==4:
        print("the number is present in the list")




s="malayalam"
k=s[::-1]
if s ==k:
    print("it is a palandrome")
else:
    print("it is not a palandrome")


q="banana"
a=0
for i in q:
    if i=="a" or i=="A":
        a+=1
print(a)


h=[1,2,3,4,5,6,7]
d=list(filter(lambda x:x%2==0,h))
e=list(map(lambda x:x**2,d))
print(e)
print(sum(e))

d=int(input("enter the number:"))
t=1
for i in range(1,d+1):
    t*=i
print(t)
