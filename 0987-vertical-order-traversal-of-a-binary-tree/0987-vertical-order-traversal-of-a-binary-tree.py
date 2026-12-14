# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        A = []
        def f(node, row, col):
            if not node:
                return
            A.append((col, row, node.val))
            f(node.left, row+1, col-1)
            f(node.right, row+1, col+1)
        f(root, 0, 0)

        A.sort()

        res = []
        p_col = float('-inf')

        for x, y, val in A:
            if x != p_col:
                res.append([])
                p_col = x

            res[-1].append(val)

        return res