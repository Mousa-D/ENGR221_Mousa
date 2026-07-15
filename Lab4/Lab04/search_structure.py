"""
Author: Mousa Almajdoubeh
Implements custom Queue and Stack data structures for BFS and DFS.
"""

class Queue():
    def __init__(self):
        self.items = []

    def add(self, item) -> None:
        """ Enqueue the item to the end of the queue """
        self.items.append(item)

    def remove(self):
        """ Dequeue the item from the queue and return it """
        return self.items.pop(0)
    
    def is_empty(self) -> bool:
        """ Returns whether or not the queue is empty """
        return len(self.items) == 0
    

class Stack():
    def __init__(self):
        self.items = []

    def add(self, item) -> None:
        """ Push an item to the top of the stack """
        self.items.append(item)

    def remove(self):
        """ Pop an item from the stack and return it """
        return self.items.pop()
    
    def is_empty(self) -> bool:
        """ Returns whether or not the stack is empty """
        return len(self.items) == 0