def factors(no):
    for i in range(1,no+1):
        if no % i == 0:
            #print("Factors Number is :")
            print(i)
def main():
    num = int(input("Enter A number :"))
    factors(num)

    
if __name__ == "__main__":
    main()
