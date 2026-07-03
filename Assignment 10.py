#Q1)

def Table(no):
    for i in range(1, 11):
        print(no * i, end=" ")

def main():
    Value = int(input("Enter a Number: "))
    Table(Value)

if __name__ == "__main__":
    main()

#Q2)

def Sum(no):
    Ans = 0

    for i in range(1, no + 1):
        Ans = Ans + i

    return Ans

def main():
    Value = int(input("Enter a Number: "))
    Ret = Sum(Value)
    print("Sum is:", Ret)

if __name__ == "__main__":
    main()    

#Q3)

def Factorial(no):
    Ans = 1

    for i in range(1, no + 1):
        Ans = Ans * i

    return Ans

def main():
    Value = int(input("Enter a Number: "))
    Ret = Factorial(Value)
    print("Factorial is:", Ret)

if __name__ == "__main__":
    main()

#Q4)

def Even(no):
    for i in range(2, no + 1, 2):
        print(i, end=" ")

def main():
    Value = int(input("Enter a Number: "))
    Even(Value)

if __name__ == "__main__":
    main()

#Q5)
def Odd(no):
    for i in range(1, no + 1, 2):
        print(i, end=" ")

def main():
    Value = int(input("Enter a Number: "))
    Odd(Value)

if __name__ == "__main__":
    main()    
