# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs_inOrder(self, node: Optional[TreeNode], sorted_values: List[int], k):
        if not node:
            return

        if len(sorted_values) == k:
            return
        
        self.dfs_inOrder(node.left, sorted_values, k)
        sorted_values.append(node.val)
        self.dfs_inOrder(node.right, sorted_values, k)

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        sorted_values = []
        self.dfs_inOrder(root, sorted_values, k)

        return sorted_values[k - 1]

        