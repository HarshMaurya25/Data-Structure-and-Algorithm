# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans = []

        def run(node):
            if not node:
                return 
            
            run(node.left)
            ans.append(node.val)
            run(node.right)
        
        run(root)

        return ans