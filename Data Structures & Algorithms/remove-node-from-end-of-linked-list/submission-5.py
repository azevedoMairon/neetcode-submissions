# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution: 
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def distFromEnd(node):
            if not node:
                return 0

            dist_from_end = distFromEnd(node.next) + 1

            if dist_from_end == n + 1:
                node.next = node.next.next
            
            return dist_from_end
        
        dummy = ListNode(0, head)
        distFromEnd(dummy)

        return dummy.next
