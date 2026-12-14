# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        Q = deque([(root, 0, 0)])
        A = []

        while Q:
            node, row, col = Q.popleft()
            A.append((col, row, node.val))

            if node.left:
                Q.append((node.left, row + 1, col - 1))

            if node.right:
                Q.append((node.right, row + 1, col + 1))

        A.sort()

        res = []
        p_col = float('-inf')

        for x, y, val in A:
            if x != p_col:
                res.append([])
                p_col = x

            res[-1].append(val)

        return res