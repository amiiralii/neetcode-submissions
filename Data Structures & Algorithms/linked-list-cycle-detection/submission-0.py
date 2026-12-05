# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        s = set()
        h = head
        while h.next:
            l = len(s)
            s.add(h)
            l2 = len(s)
            if l2 == l:
                return True
            h = h.next
        return False
            