# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:        
        head = ListNode()
        l1, l2, h = list1, list2, head

        while h:
            if l1 is None:
                h.next = l2
                break
            if l2 is None:
                h.next = l1
                break
            if l1.val <= l2.val:
                h.next = l1
                l1 = l1.next
            else:
                h.next = l2
                l2 = l2.next
            h = h.next

                        
        return head.next