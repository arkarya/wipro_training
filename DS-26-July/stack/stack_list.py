class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.empty():
            self.items.pop()
        else:
            print("No items to pop in stack")

    def display(self):
        print("Elements in queue: ", end = "")
        if self.empty():
            print("Stack is empty")
        else:
            print(self.items[::-1])

    def peek(self):
        if not self.empty():
            print(self.items[-1])
        else:
            print("Stack is empty")

    def empty(self):
        return len(self.items) == 0

def main():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    stack.display()
    stack.pop()
    stack.display()
    stack.peek()
    stack.push(10)
    stack.display()
    stack.pop()
    stack.pop()
    stack.pop()
    stack.pop()

if __name__ == '__main__':
    main()