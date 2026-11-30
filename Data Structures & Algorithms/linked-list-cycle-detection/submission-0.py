# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while slow:
            slow = slow.next
            if fast and fast.next:
                fast = fast.next.next
            else:
                fast = None
            if slow and slow == fast:
                return True
        return False