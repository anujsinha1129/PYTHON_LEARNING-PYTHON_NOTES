stack = []

def push(x):
    stack.append(x)
    print("Pushed element:", x)


def pop():
    if is_empty():
        print("Stack is empty. Cannot pop.")
    else:
        print("Popped element:", stack.pop())


def is_empty():
    return len(stack) == 0


def display():
    if is_empty():
        print("Stack is empty.")
    else:
        print("Stack elements:", stack)


def evaluate_rpn(expression):
    rpn_stack = []

    tokens = expression.split()

    for token in tokens:
        if token.isdigit():
            rpn_stack.append(int(token))

        else:
            b = rpn_stack.pop()
            a = rpn_stack.pop()

            if token == '+':
                rpn_stack.append(a + b)

            elif token == '-':
                rpn_stack.append(a - b)

            elif token == '*':
                rpn_stack.append(a * b)

            elif token == '/':
                rpn_stack.append(a / b)

    return rpn_stack.pop()


while True:
    print("""Stack Operations: 
    1. Push)
    2. Pop)
    3. Display)
    4. Evaluate RPN)
    5. Exit""")

    choice = int(input("Enter choice: "))

    if choice == 1:
        x = int(input("Enter element to push: "))
        push(x)

    elif choice == 2:
        pop()

    elif choice == 3:
        display()

    elif choice == 4:
        expression = input("Enter RPN expression: ( space-separated ) ")
        result = evaluate_rpn(expression)
        print("Result:", result)
    else:
        print("Invalid choice.")
        break