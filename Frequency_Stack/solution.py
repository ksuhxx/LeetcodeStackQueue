from collections import defaultdict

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

class FreqStack:

    def __init__(self):
        self.freq = defaultdict(int)
        self.group = defaultdict(Stack)
        self.max_freq = 0

    def push(self, val: int) -> None:
        self.freq[val] += 1
        f = self.freq[val]

        if f > self.max_freq:
            self.max_freq = f

        self.group[f].push(val)

    def pop(self) -> int:
        val = self.group[self.max_freq].pop()
        self.freq[val] -= 1

        if self.group[self.max_freq].empty():
            self.max_freq -= 1

        return val


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()
