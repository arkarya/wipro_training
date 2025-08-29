class Queue:
    def __init__(self):
        self.items = []

    def insert(self, item):
        self.items.append(item)

    def remove(self):
        if not self.empty():
            print(self.items.pop(0))
        else:
            print("Queue is empty")

    def display(self):
        if not self.empty():
            print(self.items)
        else:
            print("Queue is empty")

    def peek(self):
        print(self.items[0])

    def search(self, element):
        if not self.empty():
            for item in self.items:
                if element == item:
                    print("Element is in queue")
                    return
            print("Element is not in queue")
        else:
            print("Queue is empty")

    def empty(self):
        return len(self.items) == 0

def main():
    q = Queue()
    q.insert(1)
    q.insert(2)
    q.insert(3)
    q.display()
    q.remove()
    q.display()
    q.search(10)
    q.insert(10)
    q.peek()
    q.remove()
    q.remove()
    q.remove()
    q.remove()

if __name__ == "__main__":
    main()