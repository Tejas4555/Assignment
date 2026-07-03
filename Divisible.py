def Divisible(no):
    if (no % 3 == 0 and no % 5 == 0):
        print("It's Divisible 3 & 5 :")
    else:
        print("It's not Divisible")
    
def main ():
    print("Enter nuber for Check Divisible 3 & 5 :")
    value = int(input())
    ret = Divisible(value)
    
    
if __name__ =="__main__":
    main()