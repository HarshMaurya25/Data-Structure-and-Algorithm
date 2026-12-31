from collections import deque

class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        right = True
        dq = deque([root])
        ans = []

        while dq:
            extra = dq
            dq = deque()
            level = []

            for e in extra:
                level.append(e.val)
                if e.left:
                    dq.append(e.left)
                if e.right:
                    dq.append(e.right)

            if not right:
                level.reverse()

            ans.append(level)
            right = not right

        return ans
