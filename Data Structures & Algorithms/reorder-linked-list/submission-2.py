# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second_half = slow.next
        slow.next = None

        dummy = None

        while second_half != None:
            next_node = second_half.next
            second_half.next = dummy
            dummy = second_half
            second_half = next_node
        
        original = head
        reverse = dummy

        while reverse != None:
            a, b = original.next, reverse.next
            original.next = reverse
            reverse.next = a
            original = a
            reverse = b