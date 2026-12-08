# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1: return list2
        if not list2: return list1

        ptr1 = list1
        ptr2 = list2

        if ptr1.val > ptr2.val:
            ptr1, ptr2 = ptr2, ptr1

        head = ptr1

        while ptr1 and ptr2:
            while ptr1.next and ptr1.next.val <= ptr2.val:
                ptr1 = ptr1.next
            next_node = ptr1.next
            ptr1.next = ptr2
            ptr1, ptr2 = ptr2, next_node
        
        return head
        
