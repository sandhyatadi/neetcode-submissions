# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        tmp = head
        while tmp:
            count += 1
            tmp = tmp.next
        stop = count - n + 1
        if stop == 1:
            return head.next
        curr = head
        count = 1
        while count < stop - 1:
            curr = curr.next
            count += 1
        curr.next = curr.next.next
        return head

        
            
        