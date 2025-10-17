m=int(input("enter your total mark:"))
c=int(input("enter your maths mark:"))
p=int(input("enter your physics mark:"))
if m>=180:
    if c>=85 and p>=75:
        print("you are eligible for the college")
    else:
        print("you are not eligible for the college")
else:
    print("you are not eligible for the college")
