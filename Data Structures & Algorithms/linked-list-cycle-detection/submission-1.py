# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        head1 = set()

        while head:
            if head in head1:
                return True

            head1.add(head)
            head = head.next

        return False
        