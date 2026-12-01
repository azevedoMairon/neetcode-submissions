# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        mid_head = self.findMiddle(head)

        # from middle to end, reorder list
        mid_head = self.reverseList(mid_head)

        # now take 1 from init and 1 from new head and reassemble
        left = head
        right = mid_head
        while right:
            nextL = left.next
            nextR = right.next
            
            left.next = right
            right.next = nextL

            left = nextL
            right = nextR

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head.next
        prev = head.next = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev

    def findMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow