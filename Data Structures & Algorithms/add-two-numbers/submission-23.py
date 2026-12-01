# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        currLeft, currRight = l1, l2
        carry = 0
        dummy = ListNode(0)
        
        curr = dummy
        while currLeft or currRight or carry:
            leftValue = currLeft.val if currLeft else 0
            rightValue = currRight.val if currRight else 0
    
            print (f"currleft {leftValue}, currRight {rightValue}")

            total = leftValue + rightValue + carry
            carry = total // 10
            newDigit = total % 10

            print(f"total {total}, carry {carry}, newDigit {newDigit}")

            curr.next = ListNode(newDigit)
            print(curr.val, curr.next.val)
            curr = curr.next

            currLeft = currLeft.next if currLeft else None
            currRight = currRight.next if currRight else None
        
        return dummy.next