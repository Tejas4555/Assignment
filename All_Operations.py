def addition(no1,no2):
    num = no1 + no2
    return num

def Subtraction(no1,no2):
    num = no1 - no2
    return num

def Multiplication(no1,no2):
    num = no1 * no2
    return num

def Division(no1,no2):
    num = no1 % no2
    return num

def main():
    num1 = int(input("Enter First number :"))
    num2 = int(input("Enter Second number :"))
    
    ret = addition(num1,num2)       #addition
    print("Addition is :",ret)
    
    ret = Subtraction(num1,num2)    #Subtraction
    print("Subtraction is :",ret)
    
    ret = Multiplication(num1,num2) #Multiplication
    print("Multiplication is :",ret)
    
    ret = Division(num1,num2)       #Division
    print("Division is :",ret)
    
    
if __name__ == "__main__":
    main()