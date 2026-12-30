# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        a = ListNode(0,head)
        dum = a

        while dum:
            while dum.next and dum.next.val == val:
                dum.next = dum.next.next
            dum = dum.next
        return a.next




