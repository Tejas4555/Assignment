def odd_num(no):
    odd = []
    for i in range (1,no + 1):
        if i % 2 != 0:
            odd.append(i)
    return odd
def main():
    print("Enter A odd Number:-")
    num = int(input())
    
    ret = odd_num(num)
    print("Odd Number is :- ",ret)
if __name__ == "__main__":
    main()

