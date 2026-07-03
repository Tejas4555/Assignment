def area(no1,no2):
    ret = no1 * no2
    
    return ret
    

def main():
    length = float(input("Enter length :"))
    width = float(input("Enter width :"))
    
    value1 = area(length,width)
    print ("Area of rectangle = ",value1)
    
if __name__ == "__main__":
    main()