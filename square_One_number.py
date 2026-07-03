def square(no):
    sq = (no*no)
    return sq

def main():
    print("Enter a number:")
    value = int(input())
    
    ret = square(value)
    print("square is :",ret)
    
if __name__ == "__main__":
    main()