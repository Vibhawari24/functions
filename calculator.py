def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
print("Please select an operation: ")
print("a. Add")

print("b. Subtract")

print("c. Multiply")

print("d. Divide")
choice=input("please enter choice: a,b,c,d")
num1=int(input("please enter first number: "))
num2=int(input("please enter the second numbe: "))
if choice=="a":
    print(num1,"+",num2,"=",add(num1,num2))
elif choice=="b":
    print(num1,"-",num2,"=",sub(num1,num2))
elif choice=="c":
    print(num1,"x",num2,"=",mul(num1,num2))
elif choice=="d":
    print(num1,"/",num2,"=",div(num1,num2))
else:
    print("this is an invalid input")
