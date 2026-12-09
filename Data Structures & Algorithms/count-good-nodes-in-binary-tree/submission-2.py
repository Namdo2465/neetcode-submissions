# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_nodes = 0

        def dfs(node, max_so_far):
            nonlocal good_nodes 

            if not node:
                return

            if node.val >= max_so_far:
                good_nodes += 1
                max_so_far = node.val
            
            dfs(node.left, max_so_far)
            dfs(node.right, max_so_far)

            return
        
        dfs(root, -float('inf'))
        return good_nodes
