class Node:

    def __init__(self, val: int):
        self.val = val
        self.next = None

class Queue:

    def __init__(self):
        self.front = None
        self.rear = None
        self.length = 0

    def push(self, x: int) -> None:
        new_node = Node(x)

        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        self.length += 1

    def pop(self) -> int:
        value = self.front.val
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        self.length -= 1
        return value

    def peek(self) -> int:
        return self.front.val

    def empty(self) -> bool:
        return self.front is None

    def size(self) -> int:
        return self.length

class MyStack:

    def __init__(self):
        self.q1 = Queue()
        self.q2 = Queue()


    def push(self, x: int) -> None:
        self.q2.push(x)

        while not self.q1.empty():
            self.q2.push(self.q1.pop())

        self.q1, self.q2 = self.q2, self.q1


    def pop(self) -> int:
        return self.q1.pop()

    def top(self) -> int:
        return self.q1.peek()

    def empty(self) -> bool:
        return self.q1.empty()


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
