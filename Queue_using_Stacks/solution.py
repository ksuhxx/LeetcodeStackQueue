class Node:

    def __init__(self, val: int):
        self.val = val
        self.next = None

class Stack:

    def __init__(self):
        self.top_node = None

    def push(self, x: int) -> None:
        new_node = Node(x)
        new_node.next = self.top_node
        self.top_node = new_node

    def pop(self) -> int:
        value = self.top_node.val
        self.top_node = self.top_node.next

        return value

    def top(self) -> int:
        return self.top_node.val

    def empty(self) -> bool:
        return self.top_node is None


class MyQueue:

    def __init__(self):
        self.in_stack = Stack()
        self.out_stack = Stack()

    def push(self, x: int) -> None:
        self.in_stack.push(x)

    def pop(self) -> int:
        if self.out_stack.empty():
            while not self.in_stack.empty():
                self.out_stack.push(self.in_stack.pop())

        return self.out_stack.pop()

    def peek(self) -> int:
        if self.out_stack.empty():
            while not self.in_stack.empty():
                self.out_stack.push(self.in_stack.pop())

        return self.out_stack.top()

    def empty(self) -> bool:
        return self.in_stack.empty() and self.out_stack.empty()


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
