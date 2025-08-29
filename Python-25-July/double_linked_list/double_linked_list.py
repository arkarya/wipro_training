from dnode import Node

class DLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def insert_at_end(self, data):
        last_node= Node(data)
        if self.head is None:
            self.head = last_node
            print("Data node at end inserted successfully")
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = last_node
        last_node.prev = last

    def display_from_beginning(self):
        current = self.head
        if self.head is None:
            print("List is empty")
            return
        print("List from beginning")
        while current:
            print(current.data, end = "<->")
            current = current.next
        print("None")

    def display_from_end(self):
        last = self.head
        if self.head is None:
            print("List is empty")
            return
        print("List from end")
        while last.next:
            last = last.next
        while last:
            print(last.data, end = "<->")
            last = last.prev
        print("None")

    def search(self, key):
        current = self.head
        if current is None:
            print("List is empty")
            return
        while current:
            if current.data == key:
                print("Data found successfully")
                return
            elif current.next is None:
                print("Data is not present in the list")
                return
            else:
                current = current.next

    def delete(self, key):
        current = self.head
        if current is None:
            print("List is empty")
            return
        while current:
            prev_node = current.prev
            next_node = current.next
            if current.data == key:
                if next_node is None:
                    if prev_node is None:
                        self.head = None
                        print("Key node deleted successfully and the list is empty")
                        return
                    else:
                        prev_node.next = None
                        print("Key node deleted successfully and it was at the end of the list")
                        return
                else:
                    prev_node.next = current.next
                    next_node.prev = current.prev
                    print("Key node deleted successfully")
                    return
            else:
                current = current.next
                if current is None:
                    print("Key is not present in the list")

def main():
    dlist = DLinkedList()
    dlist.insert_at_beginning("Python")
    dlist.insert_at_end("Java")
    dlist.insert_at_end("DevOps")
    dlist.insert_at_end("Dotnet")
    dlist.insert_at_beginning("Golang")
    dlist.display_from_beginning()
    dlist.display_from_end()
    dlist.search("Python")
    dlist.delete("Dotnet")
    dlist.display_from_beginning()

if __name__ == "__main__":
    main()