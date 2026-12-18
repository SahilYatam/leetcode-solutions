# 143. Reorder List

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: ListNode) -> ListNode:
        # 1. Find the middle
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        # 2. Reverse the second half
        middleNode = slow
        prev = None
        curr = middleNode.next
        middleNode.next = None

        while curr is not None:
            nxt = curr.next
            curr.next = prev

            prev = curr
            curr = nxt

        # 3. Combine first and second half
        fTail = head
        sTail = prev

        while fTail is not None and sTail is not None:
            # 4. Save the first and second next node
            fNxtNode = fTail.next
            sNxtNode = sTail.next

            # 5. Point the reference 
            fTail.next = sTail
            sTail.next = fNxtNode

            # 6. Update the pointers
            fTail = fNxtNode
            sTail = sNxtNode


        
        return head

        
head = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)
node4 = ListNode(4)
node5 = ListNode(5)

head.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = None

sol = Solution()
ans = sol.reorderList(head)
curr = ans

while curr is not None:
    print(curr.val)
    curr = curr.next


