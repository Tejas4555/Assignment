def reverse(no):
    for i in range(no, 1, -1):
        print(i)
def main():
    num = int(input("Enter number:"))
    
    reverse(num)
    
if __name__ == "__main__":
    main()

