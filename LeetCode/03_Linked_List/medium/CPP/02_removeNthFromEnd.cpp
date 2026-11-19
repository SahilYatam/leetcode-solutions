// 19. Remove Nth Node From End of List
#include <iostream>
using namespace std;

struct ListNode
{
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};


class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode *dummy = new ListNode(0, head);

        ListNode *left = dummy;
        ListNode *right = head;

        while(n > 0 && right){
            right = right->next;
            n-=1;
        }

        while(right != nullptr){
            left = left->next;
            right = right->next;
        }

        left->next = left->next->next;

        return dummy->next;
    }
};

int main(){
    ListNode *head = new ListNode(1);
    ListNode *node2 = new ListNode(2);
    ListNode *node3 = new ListNode(3);
    ListNode *node4 = new ListNode(4);
    ListNode *node5 = new ListNode(5);

    head->next = node2;
    node2->next = node3;
    node3->next = node4;
    node4->next = node5;
    node5->next = nullptr;

    int n = 2;

    Solution sol;
    ListNode *result = sol.removeNthFromEnd(head, n);

    while(result != nullptr){
        cout << result->val << " ";
        result = result->next;
    }

    return 0;
}