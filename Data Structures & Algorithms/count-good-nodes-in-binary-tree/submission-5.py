# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    goods_count = 0

    def dfs_good(self, node: Optional[TreeNode], max_seen: float = float('-infinity')):
        if not node:
            return
        
        if node.val >= max_seen:
            max_seen = node.val
            self.goods_count += 1
        
        self.dfs_good(node.left, max_seen)
        self.dfs_good(node.right, max_seen)

    def goodNodes(self, root: TreeNode) -> int:
        self.dfs_good(root)

        return self.goods_count
        