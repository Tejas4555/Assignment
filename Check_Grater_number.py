def ChkGrater(No1,No2):
    if (No1>No2):
        print("Grater Number is :",No1)
        
    else:
        print("Grater Number is :",No2)
    
def main():
    print("Enter First number:")
    No1 = int(input())
    
    print("Enter second number:")
    No2 = int(input())

    ChkGrater(No1,No2)
if __name__ == "__main__":
    main()