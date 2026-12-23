# 138. Copy List with Random Pointer

from typing import Optional

class Node:
    def __init__(self, x: int, next: Optional['Node'] = None, random: Optional['Node'] = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        hahsMap = {}
        curr = head

        while curr is not None:
            hahsMap[curr] = Node(curr.val)
            curr = curr.next

        curr = head

        while curr is not None:
            clone = hahsMap[curr]
            clone.next = hahsMap.get(curr.next)
            clone.random = hahsMap.get(curr.random)

            curr = curr.next

        return hahsMap.get(head)



sol = Solution()

head = Node(7);
node2 = Node(13);
node3 = Node(11);
node4 = Node(10);
node5 = Node(1);

# Connect next pointers
head.next = node2;
node2.next = node3;
node3.next = node4;
node4.next = node5;
node5.next = None;

# Connect random pointers
head.random = None;
node2.random = head;   
node3.random = node5;  
node4.random = node3;  
node5.random = head;   
        
ans = sol.copyRandomList(head)
curr = ans

while curr is not None:
    print("Value: ", curr.val)
    print("Random: ", "None" if curr.random is None else curr.random.val)

    curr = curr.next

