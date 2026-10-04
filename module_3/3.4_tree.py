#tree

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = TreeNode('CEO')
node1 = TreeNode('CTO')
node2 = TreeNode('CMO')

root.left = node1
root.right = node2

print(root.right.data)

dev1 = TreeNode("Backend Dev")
dev2 = TreeNode("Frontend Dev")


node1.left = dev1
node1.right = dev2

print(root.left.left.data)

