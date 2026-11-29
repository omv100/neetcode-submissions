# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        cycle = set()
        while curr:
            if curr in cycle:
                return True
            else:
                cycle.add(curr)
                curr = curr.next
        return False
        