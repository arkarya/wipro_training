from node import Node
class SLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        last_node = Node(data)
        if self.head is None:
            self.head = last_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = last_node

    def display(self):
        current = self.head
        if current is None:
            print("List is empty")
        else:
            while current:
                print(current.data, end = "->")
                current = current.next

    def search(self, key):
        current = self.head
        if current is None:
            print("List is empty")
        else:
            while current:
                if current.data == key:
                    print("Key is present")
                    return
                elif current.next is None:
                        print("Key is not present")
                        return
                else:
                        current = current.next

    def delete(self, key):
        current = self.head
        prev = None
        while current:
            if current.data == key:
                if current.next is None:
                    if prev is None:
                        self.head = None
                        return
                    else:
                        prev.next = None
                else:
                    prev.next = current.next
                    print("Key has been deleted successfully")
                    return
            elif current.next is None:
                    print("Key is not present in the list")
            else:
                prev = current
                current = current.next

    def insert_in_between(self, data, key):
        insert_node = Node(data)
        current = self.head
        while current:
            prev = current
            if current is None:
                self.head = insert_node
                print("Data has been inserted into the list")
            elif current.data == key:
                insert_node.next = current.next
                prev.next = insert_node
                print("Data has been inserted successfully")
                return
            else:
                current = current.next

def main():
    linked_list = SLinkedList()
    linked_list.insert_at_beginning("India")
    linked_list.insert_at_end("Japan")
    linked_list.insert_at_end("Russia")
    linked_list.insert_in_between("America", "Japan")
    linked_list.delete("Japan")
    linked_list.search("India")
    linked_list.insert_at_beginning("Bharat")
    linked_list.display()

if __name__ == "__main__":
    main()