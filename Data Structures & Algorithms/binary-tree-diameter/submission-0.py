# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, node):
        # make it returns a tuple contains two values: (diameter of this subtree, depth)
        if not node:
            return (0, 0)
        leftDiameter, leftDepth = self.dfs(node.left)
        rightDiameter, rightDepth = self.dfs(node.right)
        depth = max(leftDepth, rightDepth) + 1
        diameter = leftDepth+rightDepth
        return (max(diameter, leftDiameter,rightDiameter), depth)
        
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = self.dfs(root)
        return diameter[0]