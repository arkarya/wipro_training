from node import Node

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def insert(self, data):
        node = Node(data)
        if not self.empty():
            self.rear.next = node
            self.rear = node
        else:
            self.front = self.rear = node

    def remove(self):
        if not self.empty():
            print(self.front.data)
            if self.front == self.rear:
                self.front = self.rear = self.front.next
            else:
                self.front = self.front.next
        else:
            print("Empty Queue")

    def display(self):
        if not self.empty():
            current = self.front
            while current:
                print(current.data, end='<-')
                current = current.next
            print("None")
        else:
            print("Empty Queue")

    def peek(self):
        if not self.empty():
            print(self.front.data)
        else:
            print("Empty Queue")

    def search(self, key):
        if not self.empty():
            current = self.front
            while current:
                if current.data == key:
                    print("Key is in the queue")
                    return
                else:
                    if current.data == self.rear.data:
                        print("key is not in the queue")
                        return
                    else:
                        current = current.next
        else:
            print("Queue is empty")

    def empty(self):
        return self.front is None

def main():
    q = Queue()
    q.insert(1)
    q.insert(2)
    q.insert(10)
    q.insert(20)

    q.display()
    q.remove()
    q.remove()
    q.remove()

    q.display()
    q.remove()
    q.remove()
    q.display()

if __name__ == '__main__':
    main()