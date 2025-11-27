n=input("Enter your name: ")
print("Hello",n,'\n')

while True:
    c=int(input('''
    press 1 to perform Addition
    press 2 to perform Subtraction
    press 3 to perform Multipication
    press 4 to perform Division
    press 5 to find square
    press 6 to find cube
    press 7 to find square root
    press 8 to find cube root
    press 9 to exit
    Enter your choice: '''))
    
    if c==1:
        a=int(input("enter first number: "))
        b=int(input("enter second number: "))
        s=a+b
        print("The sum is",s)
    elif c==2:
        a=int(input("enter first number: "))
        b=int(input("enter second number: "))
        d=a-b
        print("The difference is",d)
    elif c==3:
        a=int(input("enter first number: "))
        b=int(input("enter second number: "))
        p=a*b
        print("The product is",p)
    elif c==4:
        a=int(input("enter first number: "))
        b=int(input("enter second number: "))
        q=a/b
        print("The quotient is",q)
    elif c==5:
        a=int(input("enter the number: "))
        s=a**2
        print("The square is",s)
    elif c==6:
        a=int(input("enter the number: "))
        s=a**3
        print("The cube is",s)
    elif c==7:
        a=int(input("enter the number: "))
        r=a**(1/2)
        print("The square root is",r)
    elif c==8:
        a=int(input("enter the number: "))
        r=a**(1/3)
        print("The cube root is",r)
    elif c==9:
        print("Thanks for visiting!!!!!!!")
        break
    else:
        print("*****invaid choice*****")