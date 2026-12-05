# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def rec(header, i):
            print(header.val)
            if header.next is None:
                return i-1
            else:
                i = rec(header.next, i)
                if i > 0:
                    return i-1
                if i == 0:
                    tmp = header.next.next
                    header.next = tmp
                    return i-1
        h = head
        return head if rec(h, n) != 0 else None