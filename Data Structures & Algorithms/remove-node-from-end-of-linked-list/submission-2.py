# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return None
        
        # naive solution: 2pass

        # count the num of nodes, then subtract n from it
        curr = head
        count = 0
        while (curr):
            count += 1
            curr = curr.next

        if count == n:
            return head.next
        curr = head
        for _ in range(count - n - 1):
            curr = curr.next

        prev = curr
        curr = curr.next
        prev.next = curr.next

        return head