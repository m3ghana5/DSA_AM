class DLLNode:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class UniqueStack:
    def __init__(self):
        self.head = DLLNode(None)
        self.tail = DLLNode(None)

        self.head.next, self.tail.prev = self.tail, self.head

        self.pos = {}

    def _add_to_top(self, node: DLLNode):
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

    def _remove_node(self, node: DLLNode):
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        node.prev = node.next = None

    def push(self, x: int) -> None:
        if x in self.pos:
            self._remove_node(self.pos[x])

        new_node = DLLNode(x)
        self._add_to_top(new_node)
        self.pos[x] = new_node

    def pop(self):
        if self.head.next == self.tail:
            return None

        node = self.tail.prev
        self._remove_node(node)
        del self.pos[node.val]
        return node.val

    def to_list_bottom_to_top(self):
        res = []
        cur = self.head.next
        
        while cur != self.tail:
            res.append(cur.val)
            cur = cur.next
        return res


# ---------------- TEST CASES (already written) ----------------

def run_tests():
    s = UniqueStack()
    for x in [1, 3, 5, 1, 2, 7, 5]:
        s.push(x)

    # Expected bottom->top: [3, 1, 2, 7, 5]
    assert s.to_list_bottom_to_top() == [3, 1, 2, 7, 5]

    assert s.pop() == 5
    assert s.to_list_bottom_to_top() == [3, 1, 2, 7]

    s.push(2)  # duplicate -> remove old 2, push new 2 on top
    assert s.to_list_bottom_to_top() == [3, 1, 7, 2]

    assert s.pop() == 2
    assert s.pop() == 7
    assert s.pop() == 1
    assert s.pop() == 3
    assert s.pop() is None

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
