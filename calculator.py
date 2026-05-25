#calculator 

a = int(input("Enter the 1st number: "))
b= int(input("Enter the 2nd number: "))
c = input("Enter the operation: ")

if(c == '+'):
    print("The addition is: " , a+b)
elif(c == '-'):
    print("The subtraction is: " , a-b)
elif(c == '*'):
    print("The multiplication is: " , a*b) 
elif(c == '/'):
    print("The division is: " , a/b)
else:    print("Invalid operation")   