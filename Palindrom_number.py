def Palindrom_Num(n):
    temp = n
    rev = 0
    while n > 0:
        num = n % 10
        rev = (rev * 10) + num
        n = n //10
    if temp == rev:
        print("Palindrome :")
    else:
        print("Not Palindrom :")

def main ():
    num = int(input("Enter A number for Revirse Number :"))
    Palindrom_Num(num)
    
if __name__ == "__main__":
    main()