try:
    a = int(input("Enter the first number : "))
    b = int(input("Enter the second number : "))

    print("what king of operation do you want to perform. Press + for Addition\nPress - for Subtrsction\nPress * for Multiplication\nPress / for Division")

    o = input("enter the operation : ")
    match o:
        case "+":
            print(f"the result is {a+b}")

        case "-":
            print(f"the result is {a-b}")

        case "*":
            print(f"the result is {a*b}")


        case "/":
            print(f"the result is {a/b}")

except Exception as e:
    print("Enter a valide value of a & b: ")