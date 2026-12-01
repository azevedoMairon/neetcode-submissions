# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def preOrderDFS(self, nodeP, nodeQ):
        if not nodeP and not nodeQ:
            return True
        if nodeP and nodeQ and nodeP.val == nodeQ.val:
            return self.preOrderDFS(nodeP.left, nodeQ.left) and self.preOrderDFS(nodeP.right, nodeQ.right)
        else:
            return False

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        return self.preOrderDFS(p, q)  