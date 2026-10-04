#stack - LIFO
from collections import deque
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
        print(f"Item {item} has been added")
    
    def pop(self):
        if(len(self.items) == 0):
            return "Stack is empty"
        return self.items.pop()

    def view_stact(self):
        return self.items

my_stack = Stack()
my_stack.push("Apple")
my_stack.push("Mango")
my_stack.push("Banana")

print(my_stack.view_stact())
print(my_stack.pop())
print(my_stack.view_stact())


#queue -> FIFO

class Queue:
    def __init__(self):
        self.items = deque()
    
    def enqueue (self, items):
        self.items.append(items)
        print(f"Item {items} has been added")
    
    
    def dequeue(self):
        if(len(self.items) == 0):
            return "Queue is empty"
        return self.items.popleft()
    
    def view_queue(self):
        return self.items


my_queue = Queue()
my_queue.enqueue('omar')
my_queue.enqueue('abrar')
my_queue.enqueue('rakib')
print(my_queue.view_queue())
print(my_queue.dequeue())
print(my_queue.view_queue())
# print(my_queue.len())