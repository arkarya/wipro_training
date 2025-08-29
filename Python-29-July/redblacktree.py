class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.parent = None
        self.color = None


class RedBlackTree:
    def __init__(self):
        self.NULL = Node(0)
        self.NULL.color = 'Black'
        self.root = self.NULL

    def insert(self, data):
        new_node = Node(data)
        new_node.left = self.NULL
        new_node.right = self.NULL
        new_node.parent = None

        parent = None
        current = self.root

        while current != self.NULL:
            parent = current
            if new_node.data < current.data:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent

        if parent is None:
            self.root = new_node
        elif new_node.data < parent.data:
            parent.left = new_node
        else:
            parent.right = new_node

        new_node.color = 'Red'
        self.fix_insert(new_node)

    def left_rotate(self):
         y = x.right


    def right_rotate(self):
        pass

    def fix_insert(self, node):
        pass

    def inorder(self):
        pass


def main():
    tree = RedBlackTree()

if __name__ == '__main__':
    main()