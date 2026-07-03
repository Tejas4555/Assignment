def main():
    num = int(input("Enter Number of sum of first N natural Number :"))
    
    table = []
    
    for no in range(1,num+1):
        table.append(no)
    
    print("Natural Number is :-",sum(table))
    
    
if __name__ == "__main__":
    main()