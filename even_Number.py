def even_num(no):
    even = []
    for i in range(1,no + 1):
        if i % 2 == 0:
            even.append(i)
    return even
def main():
    num = int(input("Enter even Number :-"))
    
    ret = even_num(num)
    print("Even Number is :",ret)
    
if __name__ == "__main__":
    main()

