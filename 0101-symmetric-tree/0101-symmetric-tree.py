class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        
        def is_mirror(t1: TreeNode | None, t2: TreeNode | None) -> bool:
            if not t1 and not t2:
                return True
            if not t1 or not t2:
                return False
            if t1.val != t2.val:
                return False
            
            return is_mirror(t1.left, t2.right) and is_mirror(t1.right, t2.left)
        
        return is_mirror(root.left, root.right)
