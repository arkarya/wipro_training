from cnode import Node

class CLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            new_node.next = self.head
            self.head = new_node

    def insert_at_end(self, data):
        last_node = Node(data)
        current = self.head
        if current is None:
            self.head = last_node
            last_node.next = last_node
            return

        while current.next != self.head:
            current = current.next
        current.next = last_node
        last_node.next = self.head

    def display(self):
        current = self.head
        if current is None:
            print("List is empty")
            return
        while current:
            print(current.data, end = "<->")
            if current.next == self.head:
                print(self.head.data)
                break
            else:
                current = current.next

    def search(self, key):
        current = self.head
        if current is None:
            print("List is empty")
            return

        while current:
            if current.data == key:
                print("Search Key is found")
                return
            else:
                if current.next == self.head:
                    print("Search Key is not present in the list")
                else:
                    current = current.next


    def delete(self, key):
        current = self.head
        prev_node = None
        while current:
            if current.data == key:
                if current.next == self.head:
                    self.head = None
                    print("Key node has been deleted and the list is empty")
                    return
                else:
                    prev_node.next = current.next
                    print("Key node has been deleted.")
                    return
            else:
                if current.next == self.head:
                    print("Key is not present in the list")
                    break
                else:
                    prev_node = current
                    current = current.next


    def insert_in_between(self, data, after):
        insert_node = Node(data)
        current = self.head
        while current:
            if current.data == after:
                insert_node.next = current.next
                current.next = insert_node
                print("Data node has been inserted into the list")
                return
            else:
                if current.next == self.head:
                    print("After node is not present in the list")
                    break
                else:
                    current = current.next

def main():
    clinked_list = CLinkedList()
    clinked_list.insert_at_beginning(1)
    clinked_list.insert_at_end(2)
    clinked_list.insert_at_end(3)
    clinked_list.display()
    clinked_list.search(3)
    clinked_list.insert_in_between(4, 2)
    clinked_list.display()
    clinked_list.delete(4)
    clinked_list.display()

if __name__ == "__main__":
    main()