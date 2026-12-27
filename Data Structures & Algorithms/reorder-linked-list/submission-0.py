# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find half the array length in one pass, with fast/slow pointer

        fast = slow = head
        while (fast and fast.next):
            fast = fast.next.next
            slow = slow.next

        l2 = slow.next
        slow.next = None

        # l2 is now the middle of the array. split the array there. reverse l2
        prev = None
        while (l2):
            next = l2.next
            l2.next = prev
            prev = l2
            l2 = next

        list1 = head
        list2 = prev
        
        while (list1 and list2):
            tmp1, tmp2 = list1.next, list2.next
            list1.next = list2
            list2.next = tmp1
            list1, list2 = tmp1, tmp2
            


            