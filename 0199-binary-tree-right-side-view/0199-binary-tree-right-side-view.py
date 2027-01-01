# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        ans = []
        stack = []


        if not root:
            return []
        stack.append(root)

        while stack:
            temp = stack
            stack = []

            if temp and temp[-1]:
                ans.append(temp[-1].val)

            for t in temp:
                if t.left:
                    stack.append(t.left)
                if t.right:
                    stack.append(t.right)
        
        return ans