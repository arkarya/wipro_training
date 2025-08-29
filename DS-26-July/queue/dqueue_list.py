class DQueue:
    def __init__(self):
        self.queue = []

    def insert_at_start(self, item):
        self.queue.insert(0, item)
        print(f"{item} is inserted at start")

    def insert_at_end(self, item):
        self.queue.append(item)
        print(f"{item} inserted at end")

    def remove_from_start(self):
        print("Element removed from start : ", self.queue.pop(0))

    def remove_from_end(self):
        print("Element removed from end : ", self.queue.pop(-1))

    def display_forward(self):
        print(self.queue)

    def display_backward(self):
        print(self.queue[::-1])

    def peek(self):
        print(self.queue[0])

    def search(self, element):
        if not self.empty():
            for item in self.queue:
                if item == element:
                    print("Element is present in the queue")
                    return
        else:
            print("Element is not present in the queue")

    def empty(self):
        return len(self.queue) == 0

def main():
    d = DQueue()
    d.insert_at_start("India")
    d.display_forward()
    d.insert_at_end("America")
    d.display_forward()
    d.display_backward()
    d.insert_at_end("Japan")
    d.insert_at_start("America")
    d.remove_from_start()
    d.display_forward()
    d.remove_from_end()
    d.display_forward()

if __name__ == '__main__':
    main()

