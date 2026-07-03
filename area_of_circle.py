def circle(radius):
    result = 3.14*radius*radius
    return result

def main():
    radius = float(input("Enter Radius :"))
    no = circle(radius)
    print("Area of circle : ",no)
    
    
if __name__ == "__main__":
    main()