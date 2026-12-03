# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ptr1 = None
        ptr2 = head
        
        while ptr2 != None:
            next_node = ptr2.next
            ptr2.next = ptr1
            ptr1 = ptr2
            ptr2 = next_node

        return ptr1