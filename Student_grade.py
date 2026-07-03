def Grade(no):
    if(no >= 75):
        print("Congratulation you are Distinction...!")
    elif(no >= 60):
        print("First Class")
    elif(no >= 50):
        print("Second Class")
    else:
        print("fail")        

def main():
    Marks = float(input("Enter your marks :"))
    Grade(Marks)
if __name__ == "__main__":
    main()