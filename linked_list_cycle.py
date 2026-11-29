class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


def hasCycle(head: ListNode) -> bool:
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True

    return False


if __name__ == "__main__":
    # Ejemplo 1: [3, 2, 0, -4], pos = 1 -> True
    n1 = ListNode(3)
    n2 = ListNode(2)
    n3 = ListNode(0)
    n4 = ListNode(-4)
    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n2
    assert hasCycle(n1) is True

    # Ejemplo 2: [1, 2], pos = 0 -> True
    a1 = ListNode(1)
    a2 = ListNode(2)
    a1.next = a2
    a2.next = a1
    assert hasCycle(a1) is True

    # Ejemplo 3: [1], pos = -1 -> False
    s1 = ListNode(1)
    assert hasCycle(s1) is False

    # Lista vacía -> False
    assert hasCycle(None) is False
