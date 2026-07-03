def sum_digit(n):
    no = 0
    while n > 0:
        num = n % 10
        no = no + num
        n = n //10
    return no

def main ():
    num = int(input("Enter A number for Sum of Digit :"))
    value = sum_digit(num)
    print("Sum of digit is :",value)
if __name__ == "__main__":
    main()