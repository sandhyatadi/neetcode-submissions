# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(0)
        dummy.next = head

        groupPrev = dummy

        while True:
            # Find the kth node from groupPrev
            kth = groupPrev
            count = 0

            while kth.next and count < k:
                kth = kth.next
                count += 1

            # If fewer than k nodes remain, leave them unchanged
            if count < k:
                break

            groupNext = kth.next

            # Reverse the current group
            prev = groupNext
            curr = groupPrev.next

            while curr != groupNext:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            # Connect the reversed group to the previous part
            temp = groupPrev.next
            groupPrev.next = kth
            groupPrev = temp

        return dummy.next
    


        