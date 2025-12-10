class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

def sum_values(root):
    # Recursively sum all node values in the binary tree
    if root is None:
        return 0
    # Sum the value of the current node and the values of the left and right subtrees
    return root.val + sum_values(root.left) + sum_values(root.right)


# Test
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)


print(f"The summary of all node values is {sum_values(root)}")


