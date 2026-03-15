# Implementation of simple tree
class Node:
    def __init__(self, data):
        self.left = None
        self.right = None
        self.data = data
    

# Preorder Traversal
def preorder(node):
    # Base Case
    if node is None:
        return
    
    print(node.data, end=' ')
    
    preorder(node.left)
    preorder(node.right)

# Inorder Traversal
def inorder(node):
    if node is None:
        return
    
    inorder(node.left)
    print(node.data, end=' ')
    inorder(node.right)

# Postorder Traversal
def postorder(node):
    if node is None:
        return
    
    postorder(node.left)
    postorder(node.right)
    print(node.data, end=' ')


if __name__ == '__main__':
    # Creating Node
    first_node = Node(10)
    second_node = Node(20)
    third_node = Node(30)
    fourth_node = Node(40)
    fifth_node = Node(50)
    sixth_node = Node(60)
    seventh_node = Node(70)

    # Connecting Node
    first_node.left = second_node
    first_node.right = third_node
    second_node.left = fourth_node
    second_node.right = fifth_node
    third_node.left = sixth_node
    third_node.right = seventh_node

    print("Preorder Traversal: ", end=' ')
    preorder(first_node)
    print("\n", end='')

    print("Inorder Traversal: ", end=' ')
    inorder(first_node)
    print("\n", end='')

    print("Postorder Traversal: ", end=' ')
    postorder(first_node)
    print("\n", end='')





