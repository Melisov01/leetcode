from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Input: head = [1,2,3,4,5]
# Output: [5,4,3,2,1]

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        previous = None 
        current = head

        while current:
            next_node = current.next
            current.next = previous 
            previous = current 
            current = next_node

        return previous