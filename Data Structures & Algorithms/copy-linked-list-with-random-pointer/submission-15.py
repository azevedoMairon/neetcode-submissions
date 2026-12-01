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
        if not head:
            return None

        old_to_new_map = {}

        self._rawCopyList(head, old_to_new_map)
        self._mapRandomValues(head, old_to_new_map)

        return old_to_new_map[head]
    
    def _rawCopyList(self, head: 'Optional[Node]', old_to_new_map) -> None:
        curr = head

        while curr:
            old_to_new_map[curr] = Node(curr.val)
            curr = curr.next
        
        return None
    
    def _mapRandomValues(self, head: 'Optional[Node]', old_to_new_map) -> None:
        curr = head
        while curr:
            if curr.next:
                old_to_new_map[curr].next = old_to_new_map[curr.next]
            if curr.random:
                old_to_new_map[curr].random = old_to_new_map[curr.random]
            curr = curr.next
