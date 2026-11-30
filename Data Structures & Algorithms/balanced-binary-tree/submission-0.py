# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, node):
        if not node:
            return True, 0
        
        isBalancedL, heightL = self.dfs(node.left)
        isBalancedR, heightR = self.dfs(node.right)

        return isBalancedL and isBalancedR and abs(heightL-heightR) <= 1, \
        max(heightL, heightR)+1
        
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        res, _ = self.dfs(root)
        return res