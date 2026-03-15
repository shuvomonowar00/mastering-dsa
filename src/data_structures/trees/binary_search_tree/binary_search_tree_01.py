class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(node, val):
    if not node:
        node = Node(val)
        return node
    elif val < node.value:
        node.left = insert(node.left, val)
    elif val > node.value:
        node.right = insert(node.right, val)
    return node

def inorder(root):
    if not root:
        return
    inorder(root.left)
    print(root.value, end=' ')
    inorder(root.right)

def preorder(root):
    if not root:
        return
    print(root.value, end=' ')
    preorder(root.left)
    preorder(root.right)

def postorder(root):
    if not root:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.value, end=' ')

# Build BST
root = None
values = [8, 3, 10, 1, 6, 14, 4, 7, 13]
for val in values:
    root = insert(root, val)

print("Inorder Traversal:")
inorder(root)
print("\nPreorder Traversal:")
preorder(root)
print("\nPostorder Traversal:")
postorder(root)