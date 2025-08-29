class PriorityQueue:
    def __init__(self):
        self.queue = []

    def insert(self, item):
        self.queue.append(item)

    def remove(self):
        priority = int(input("0. Minimum Priority\n1. Maximum Priority\nEnter your priority to remove: "))
        if not self.empty():
            if priority:
                self.queue = self.max_priority()
            else:
                self.queue = self.min_priority()

            print(self.queue.pop())
        else:
            print("Queue is empty")

    def display(self):
        print("Elements in queue : ", self.queue)

    def peek(self):
        if not self.empty():
            print("First item in queue is : ", self.queue[0])
        else:
            print("No items in queue")

    def search(self, element):
        if not self.empty():
            for item in self.queue:
                if item == element:
                    print("Element is in queue")
                    return
                else:
                    print("Element is not in queue")
        else:
            print("No items in queue")

    def empty(self):
        return len(self.queue) == 0

    def min_priority(self):
        self.queue.sort()
        return self.queue

    def max_priority(self):
        self.queue.sort(reverse = True)
        return self.queue

def main():
    q = PriorityQueue()
    q.insert(1)
    q.insert(2)
    q.insert(3)

    q.display()

    q.remove()
    q.peek()
    q.remove()
    q.remove()

    q.display()
    q.remove()

if __name__ == '__main__':
    main()