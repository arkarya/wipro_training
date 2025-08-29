class CustomQueue:
    def __init__(self):
        self.queue = []

    def insert(self, item):
        self.queue.append(item)
        print(f"{item} inserted.")

    def insert_before(self, element, insert_item):
        if not self.empty():
            index = self.queue.index(element)
            self.queue.insert(index, insert_item)
        else:
            self.queue.append(insert_item)
        print(f"{insert_item} inserted before {element} in the queue")

    def insert_after(self, element, insert_item):
        if not self.empty():
            index = self.queue.index(element)
            self.queue.insert(index + 1, insert_item)
        else:
            self.queue.append(insert_item)
        print(f"{insert_item} inserted after {element} in the queue")

    def remove(self, del_item):
        if not self.empty():
            index = self.queue.index(del_item)
            self.queue.pop(index)
        else:
            print("No more elements in the queue")

    def display(self):
        print(self.queue)

    def peek(self):
        print("Element at the start of the queue is : ", self.queue[0])

    def empty(self):
        return len(self.queue) == 0

def main():
    q = CustomQueue()
    q.insert(1)
    q.insert(2)
    q.insert(3)
    q.display()
    q.insert_before(2, 2.5)
    q.insert_after(3, 3.6)
    q.display()
    q.remove(3.6)
    q.display()
    q.peek()

if __name__ == '__main__':
    main()