from dnode import Node

class DQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def insert_at_start(self, element):
        new_node = Node(element)
        if not self.empty():
            self.front.prev = new_node
            new_node.next = self.front
            self.front = new_node
        else:
            self.front = self.rear = new_node
        print(f"{element} inserted at the start of the queue")

    def insert_at_end(self, element):
        new_node = Node(element)
        if not self.empty():
            new_node.prev = self.rear
            self.rear.next = new_node
            self.rear = new_node
        else:
            self.front = self.rear = new_node
        print(f"{element} inserted at the end of the queue")

    def remove_from_start(self):
        if not self.empty():
            if self.front == self.rear:
                self.front = self.rear = self.front.next
            else:
                self.front = self.front.next
                self.front.prev = None
        else:
            print("Queue is empty")
        print("Element removed from the start of the queue")

    def remove_from_end(self):
        if not self.empty():
            if self.rear == self.front:
                self.rear = self.front = self.rear.next
            else:
                self.rear = self.rear.prev
                self.rear.next = None
        else:
            print("Queue is empty")
        print("Element removed from the end of the queue")

    def display_forward(self):
        if not self.empty():
            current = self.front
            while current:
                print(current.data, end = "<->")
                current = current.next
            print("None")
        else:
            print("Queue is empty")

    def display_backward(self):
        if not self.empty():
            previous = self.rear
            while previous:
                print(previous.data, end = "<->")
                previous = previous.prev
            print("None")
        else:
            print("Queue is empty")

    def peek(self):
        if not self.empty():
            print(self.front.data)
        else:
            print("No items in queue")

    def search(self, element):
        if not self.empty():
            current = self.front
            while current:
                if current.data == element:
                    print("Element is present in queue")
                    return
                else:
                    if current.data == self.rear.data:
                        print("Element is not present in queue")
                    else:
                        current = current.next
        else:
            print("Queue is empty")

    def empty(self):
        return self.front is None

def main():
    d = DQueue()
    d.insert_at_start("India")
    d.display_forward()
    d.insert_at_end("America")
    d.display_forward()
    d.display_backward()
    d.insert_at_end("Japan")
    d.insert_at_start("America")
    d.display_forward()
    d.remove_from_start()
    d.display_forward()
    d.remove_from_end()
    d.display_forward()

if __name__ == '__main__':
    main()