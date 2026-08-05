import time

class Stack:
    items = []

    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[len(self.items) - 1]

    def size(self):
        return len(self.items)

    def display(self):
        return self.items


s = Stack()
start = time.time()
MAX_SIZE = 5

while True:
    print("\nStack Operations")

    ch = int(input(
        "\n1. push()"
        "\n2. pop()"
        "\n3. display()"
        "\n4. Top (peek)"
        "\n5. exit"
        "\nMake your choice: "
    ))

    if ch == 1:
        if s.size() == MAX_SIZE:
            print("Stack Overflow")
        else:
            val = input("Enter value to be pushed: ")
            s.push(val)

    elif ch == 2:
        if s.isEmpty():
            print("Stack Underflow")
        else:
            print("Popped item is", s.pop())

    elif ch == 3:
        if s.isEmpty():
            print("Stack is EMPTY")
        else:
            print("Stack Items are:")
            print(s.display())

    elif ch == 4:
        if s.isEmpty():
            print("Stack is EMPTY")
        else:
            print("The top element is (peek):", s.peek())

    elif ch == 5:
        break

    else:
        print("Invalid Choice")

end = time.time()
    sprint("Run time of the program is", end - start)