def cube(no):
    cu =(no*no*no)
    
    return cu


def main():
    print("Enter A number for Cube :")
    value = int(input())
    
    ret = cube(value)
    print("Cube is :",ret)
if __name__ == "__main__":
    main()
    