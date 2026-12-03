# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = l1
        list1 = ""

        while head:
            list1 += str(head.val)
            head = head.next

        head = l2
        list2 = ""

        while head:
            list2 += str(head.val)
            head = head.next
        
        list1, list2 = list1[::-1], list2[::-1]

        list3 = str(int(list1) + int(list2))
        list3 = list3[::-1]
        list3 = list(list3)

        for idx, word in enumerate(list3):
            list3[idx] = int(word)
            list3[idx] = ListNode(list3[idx])

        n = len(list3)
        i = 1
        head = list3[0]
        curr = head
        while i < n:
            head.next = list3[i] 
            head = head.next
            i += 1
        
        return curr