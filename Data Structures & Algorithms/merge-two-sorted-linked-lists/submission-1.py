# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1: return list2
        if not list2: return list1

        a, b = list1, list2
        if a.val > b.val:
            a, b = b, a
        
        head = a

        while a and b:
            while a.next and a.next.val <= b.val:
                a = a.next
            nxt = a.next
            a.next = b
            a, b = b, nxt
        
        return head