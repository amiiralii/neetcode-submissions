# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        def bring_last_early(header):
            if header.next.next is None: return header
            tmp = header
            while tmp.next.next:
                tmp = tmp.next
            tmp.next.next = header.next
            header.next = tmp.next 
            tmp.next = None
            return header

        h = head
        if head.next:
            while h.next.next:
                h = bring_last_early(h)
                h = h.next.next
                print(h.val)
                if h.next is None: break
