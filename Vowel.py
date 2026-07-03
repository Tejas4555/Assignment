def Vowel(ch):
    if ch in ('a','i','o','u','s','A','I','O','U','S'):
        print("It's Vowel Number :")
    
    else:
        print("It's Not Vowel Number")
    

def main():
    char = str(input("Enter Singale Character :-"))
    Vowel(char)
    
if __name__ == "__main__":
    main()