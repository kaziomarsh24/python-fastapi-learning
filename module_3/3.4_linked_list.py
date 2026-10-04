#linked list

class Node:
    def __init__(self, data):
        self.data = data
        self.next = next
    
node1 = Node('Kazi')
node2 = Node('Omar')
node3 = Node('Abrar')

node1.next = node2
node2.next = node3



print(node1.next.data)
print(node1.next.next.data)
