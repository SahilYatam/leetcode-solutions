# 19. Remove Nth Node From End of List

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next: ListNode | None = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)

        left = dummy
        right = head 

        n+=1

        # left prt will point dummy node
        # right ptr will point head 1+ node
        # gap between in left and right will be n
        while n > 0 and right:
            right = right.next
            n -= 1

        while right is not None:
            left = left.next
            right = right.next

        # delete n node    
        left.next = left.next.next

        return dummy.next



head = ListNode(1);
node2 = ListNode(2);
node3 = ListNode(3);
node4 = ListNode(4);
node5 = ListNode(5);

n = 2;

head.next = node2;
node2.next = node3;
node3.next = node4;
node4.next = node5;
node5.next = None;


# head = ListNode(1)
# node2 = ListNode(2)

# head.next = node2;
# node2.n = None;
# n= 2

sol = Solution()
result = sol.removeNthFromEnd(head, n)

while result is not None:
    print(result.val, end=" " "\n")
    result = result.next
