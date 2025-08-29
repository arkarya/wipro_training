from node import Node

class Stack:
    def __init__(self):
        self.rear = None

    def push(self, data):
        new_item = Node(data)
        if not self.empty():
            new_item.next = self.rear
            self.rear = new_item
        else:
            self.rear = new_item

    def pop(self):
        current = self.rear
        if not self.empty():
            print(self.rear.data)
            self.rear = current.next
        else:
            print("Stack Empty")

    def peek(self):
        if not self.empty():
            print(self.rear.data)
        else:
            print("Stack Empty")

    def display(self):
        current = self.rear
        if not self.empty():
            while current:
                print(current.data, end = "<-")
                current = current.next
            print("None")
        else:
            print("Stack is empty")

    def empty(self):
        return self.rear is None

def main():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    stack.display()
    stack.pop()
    stack.display()
    stack.push(10)
    stack.peek()
    stack.display()
    stack.pop()
    stack.pop()
    stack.pop()
    stack.pop()
if __name__ == "__main__":
    main()
