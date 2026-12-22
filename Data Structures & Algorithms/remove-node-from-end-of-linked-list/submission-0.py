# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        length = 0
        # get to the end of the list 
        while curr:
            curr = curr.next
            length += 1
        # one pos before the node we need to delete
        pos = length - n
        # special case: need to delete head
        if n == length:
            return head.next
        curr = head
        while pos > 1:
            pos -= 1
            curr = curr.next
        # now we are at position where node that needs to be deleted is the next from curr
        temp = curr.next
        curr.next = temp.next
        return head


        

