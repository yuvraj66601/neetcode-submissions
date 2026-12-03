"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        otn={None: None}
        curr=head
        while curr:
            copy=Node(curr.val)
            otn[curr]=copy
            curr=curr.next

        curr=head
        while curr:
            copy=otn[curr]
            copy.next=otn[curr.next]
            copy.random=otn[curr.random]
            curr=curr.next

        return otn[head]       
    
        