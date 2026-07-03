def perfect(no):
    total = 0
    
    for i in range (1,no):
        if no % i == 0:
            total += i 
    if total == no:
        print("Perfect Number")
    else:
        print("Not perfect number")
     
    

def main():
    num = int(input("Enter number for check perfect or not :"))
    perfect(num)
    
if __name__ == "__main__":
    main()