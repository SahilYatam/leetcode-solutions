// 143. Reorder List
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

class Solution
{
public:
    void reorderList(ListNode *head)
    {
        // Edge case: empty list or single-node list requires no reordering
        if (head == nullptr || head->next == nullptr)
        {
            return;
        }

        // 1. Find the middle of the linked list
        ListNode *slow = head;
        ListNode *fast = head;

        // 'fast' moves twice as fast, so checking 'fast' and 'fast->next' is sufficient
        while (fast != nullptr && fast->next != nullptr)
        {
            slow = slow->next;
            fast = fast->next->next;
        }

        // 2. Reverse the second half of the list
        ListNode *second = slow->next;
        slow->next = nullptr; // Sever the list into two halves
        ListNode *prev = nullptr;

        while (second != nullptr)
        {
            ListNode *temp = second->next; // Save next node
            second->next = prev;           // Reverse pointer
            prev = second;                 // Advance prev
            second = temp;                 // Advance second
        }

        // 3. Merge the first half and the reversed second half
        ListNode *first = head;
        second = prev; // 'prev' is now the head of the reversed second half

        while (first != nullptr && second != nullptr)
        {
            ListNode *temp1 = first->next;
            ListNode *temp2 = second->next;

            first->next = second;
            second->next = temp1;

            first = temp1;
            second = temp2;
        }
    }
};

int main()
{
    ListNode *head = new ListNode(1);
    ListNode *node2 = new ListNode(2);
    ListNode *node3 = new ListNode(3);
    ListNode *node4 = new ListNode(4);

    head->next = node2;
    node2->next = node3;
    node3->next = node4;
    node4->next = nullptr;

    Solution sol;

    sol.reorderList(head);

    // Traverse and print the modified list using the original 'head' pointer
    ListNode *current = head;
    while (current != nullptr)
    {
        cout << current->val << " -> ";
        current = current->next;
    }
    cout << "nullptr" << endl;

    // Best Practice: Free allocated memory to prevent memory leaks
    current = head;
    while (current != nullptr)
    {
        ListNode *temp = current;
        current = current->next;
        delete temp;
    }

    return 0;
}
