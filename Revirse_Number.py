def Revirse_Num(n):
    rev = 0
    while n > 0:
        num = n % 10
        rev = (rev * 10) + num
        n = n //10
    return rev

def main ():
    num = int(input("Enter A number for Revirse Number :"))
    value = Revirse_Num(num)
    print("Sum of digit is :",value)
if __name__ == "__main__":
    main()