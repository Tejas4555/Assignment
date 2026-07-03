
def main(): 
    Num = int(input("Enter A number for which you want Table :"))
    
    table = []
    
    for no in range(1,11):
        table.append(Num*no)
        
    print("Table Is :-",table)
    

if __name__ == "__main__": 
    main()
