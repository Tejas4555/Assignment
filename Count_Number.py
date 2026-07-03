def count_digit(no):
    count = 0
    
    while no > 0:
        no = no // 10
        count = count + 1
    return count

def main():
    num = int(input("Enter Nmber :"))
    ret = count_digit(num)
    
    print("Number Count is :",ret)
    
if __name__ =="__main__":
    main()