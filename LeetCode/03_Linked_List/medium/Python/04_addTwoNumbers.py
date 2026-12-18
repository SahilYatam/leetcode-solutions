# 2. Add Two Numbers

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        curr = dummy

        carry = 0

        while l1 or l2 or carry:
            v1 = l1.val if l1 is not None else 0
            v2 = l2.val if l2 is not None else 0

            # new digit
            val = v1 + v2 + carry
            carry = val // 10
            val = val % 10
            curr.next = ListNode(val)

            # update pointers
            curr = curr.next
            l1 = l1.next if l1 is not None else None
            l2 = l2.next if l2 is not None else None

        return dummy.next



sol = Solution()

headL1 = ListNode(2)
node2L1 = ListNode(4)
node3L1 = ListNode(3)

headL1.next = node2L1
node2L1.next = node3L1
node3L1.next = None

headL2 = ListNode(5)
node2L2 = ListNode(6)
node3L2 = ListNode(4)

headL2.next = node2L2
node2L2.next = node3L2
node3L2.next = None

ans = sol.addTwoNumbers(headL1, headL2)
curr = ans

while curr != None:
    print(curr.val)
    curr = curr.next

# Excepted Output: [7, 0, 8]

