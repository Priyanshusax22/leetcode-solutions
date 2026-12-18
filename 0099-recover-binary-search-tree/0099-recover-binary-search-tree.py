# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """

        A = []

        def f(node):
            if not node:
                return

            f(node.left)
            A.append(node)
            f(node.right)

        f(root)

        first = None
        second = None

        for i in range(len(A) - 1):
            if A[i].val > A[i + 1].val:
                if first is None:
                    first = A[i]

                second = A[i + 1]

        first.val, second.val = second.val, first.val