from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

    # Insert data (Binary Search Tree ordering: left < parent <= right)
    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, current, data):
        if data < current.data:
            if current.left is None:
                current.left = Node(data)
            else:
                self._insert_recursive(current.left, data)
        else:
            if current.right is None:
                current.right = Node(data)
            else:
                self._insert_recursive(current.right, data)

    # Depth-First Traversals
    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.data, end=" ")
            self.inorder(node.right)

    def preorder(self, node):
        if node:
            print(node.data, end=" ")
            self.preorder(node.left)
            self.preorder(node.right)

    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.data, end=" ")

    # Breadth-First (Level-Order) Traversal
    def level_order(self):
        if not self.root:
            return
        queue = deque([self.root])
        while queue:
            current = queue.popleft()
            print(current.data, end=" ")
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)

# Example Usage
tree = BinaryTree()
for val in [10, 5, 15, 3, 7, 12, 20]:
    tree.insert(val)

print("In-order:   ", end=""); tree.inorder(tree.root)    # 3 5 7 10 12 15 20
print("\nPre-order:  ", end=""); tree.preorder(tree.root)   # 10 5 3 7 15 12 20
print("\nPost-order: ", end=""); tree.postorder(tree.root)  # 3 7 5 12 20 15 10
print("\nLevel-order:", end=""); tree.level_order()         # 10 5 15 3 7 12 20