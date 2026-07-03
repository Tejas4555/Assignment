def fact(no):
    fact = 1
    for i in range(1,no+1):
        fact *= i
    return fact


def main():
    num = int(input("Enter number for Factorial number :-"))
    
    ret = fact(num)
    print("Factorial Number is :",ret)
    
if __name__ == "__main__":
    main()