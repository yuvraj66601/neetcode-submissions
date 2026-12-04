# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1=l1
        curr2=l2
        carry=0
        dummy=ListNode
        prev=dummy

        while curr1 or curr2 or carry:
            v1=curr1.val if curr1 else 0
            v2=curr2.val if curr2 else 0

            nval=v1+v2+carry
            carry=nval//10
            val=nval%10
            nnn=ListNode(val)

            prev.next=nnn
            prev=nnn

            curr1=curr1.next if curr1 else None
            curr2=curr2.next if curr2 else None


        return dummy.next    

            
        