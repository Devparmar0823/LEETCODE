# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        # Map each value to its index in inorder for O(1) lookups
        inorder_index_map = {val: idx for idx, val in enumerate(inorder)}
        self.preorder_idx = 0

        def helper(left: int, right: int) -> TreeNode | None:
            # Base case: if there are no elements to construct the subtree
            if left > right:
                return None

            # Pick the current preorder element as the root and advance the pointer
            root_val = preorder[self.preorder_idx]
            self.preorder_idx += 1
            root = TreeNode(root_val)

            # Split inorder into left and right subtrees using the root's index
            mid = inorder_index_map[root_val]
            
            # Build left subtree first (since preorder visits Root -> Left -> Right)
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)

            return root

        return helper(0, len(inorder) - 1)
