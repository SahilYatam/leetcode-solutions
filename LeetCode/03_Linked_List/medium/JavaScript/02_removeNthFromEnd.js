// 19. Remove Nth Node From End of List

class ListNode {
    constructor(val = 0, next = null) {
        this.val = val;
        this.next = next;
    }
}

/**
 * @param {ListNode} head
 * @param {number} n
 * @return {ListNode}
 */

const removeNthFromEnd = function (head, n) {
    // Create a dummy node before the head.
    // This makes removing the first node easier because
    // every node, including the original head, has a previous node.
    let dummy = new ListNode(0, head);

    // left will eventually stop at the node BEFORE the one to remove.
    // right will move ahead first, creating a gap of n nodes between them.
    let left = dummy;
    let right = head;

    // STEP 1: Move right forward by n nodes.
    // This creates a gap of n nodes between left and right.
    while(n > 0 && right !== null){
        right = right.next;
        n--;
    }

    // STEP 2: Move both pointers forward together.
    // When right reaches null (the end of the list),
    // left will be immediately BEFORE the node we want to remove.
    while (right !== null) {
        left = left.next;
        right = right.next;
    }

    // STEP 3: Remove the target node by skipping over it.
    // Before: left -> target -> next
    // After:  left ------------> next
    left.next = left.next.next;

    return dummy.next;
};

let head = new ListNode(1);
let node2 = new ListNode(2);
let node3 = new ListNode(3);
let node4 = new ListNode(4);
let node5 = new ListNode(5);

head.next = node2;
node2.next = node3;
node3.next = node4;
node4.next = node5;

let n = 2;
let result = removeNthFromEnd(head, n);

// Print every node in the updated list.
while (result !== null) {
    console.log(result.val);
    result = result.next;
}
