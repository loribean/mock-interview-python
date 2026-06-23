# Mock Interview — Lowest Common Ancestor of a Binary Tree
#
# Given the root of a binary tree and two distinct nodes `p` and `q` that are
# both guaranteed to exist in the tree, return their lowest common ancestor (LCA).
#
# The lowest common ancestor of two nodes p and q is the LOWEST (deepest) node
# in the tree that has BOTH p and q as descendants. A node is allowed to be a
# descendant of itself — so if p is an ancestor of q, then p is their LCA.
#
# Each node is defined as:
#
#   class TreeNode:
#       def __init__(self, val):
#           self.val = val
#           self.left = None
#           self.right = None
#
# This is a general BINARY TREE — NOT a binary search tree. Values are not
# ordered, and node values are unique.
#
# You are given references to the actual `p` and `q` node objects (not just
# their values).
#
# Example:
#
#          3
#        /   \
#       5     1
#      / \   / \
#     6   2 0   8
#        / \
#       7   4
#
#   p = node(5), q = node(1)   ->  LCA = node(3)
#   p = node(5), q = node(4)   ->  LCA = node(5)   (5 is an ancestor of 4, and of itself)
#   p = node(6), q = node(4)   ->  LCA = node(5)
#   p = node(7), q = node(8)   ->  LCA = node(3)

def lowestCommonAncestor(root, p, q): 
        
        def dfs(node):
                if not node:
                        return
                
                if node is p or node is q:
                        return node
                
                left = dfs(node.left)
                right = dfs(node.right)

                if left and right:
                        return node
                if left :
                        return left
                if right:
                        return right

        return dfs(root)


# --- Session Notes ---
#
# Problem: LCA in a GENERAL binary tree (NOT a BST). Recursive post-order DFS.
#
# Core idea: the recursive function returns a NODE, not a boolean -- either p, q,
# the LCA, or None. By returning nodes, the answer bubbles up automatically.
#   def dfs(node):
#       if not node:            return None      # fell off the tree
#       if node is p or node is q: return node   # found a target (return the NODE)
#       left  = dfs(node.left)
#       right = dfs(node.right)
#       if left and right: return node           # p and q split across subtrees -> LCA
#       return left if left else right           # bubble up whichever side found something
#
# Bugs hit this session (all about being consistent with "return a node"):
#   - return True/False instead of the node -> breaks the ancestor case (final answer
#     becomes a bool). Return `node`.
#   - `left & right` (bitwise) instead of `left and right` (logical). Bitwise & crashes
#     on None (None & None -> TypeError) and isn't defined on TreeNode.
#   - returning node.left / node.right instead of left / right -> returns the immediate
#     child, discarding the deep bubbled-up result -> wrong LCA when it's deeper than a child.
#   - Prefer identity `node is p` over `node.val == p.val` (robust even if values repeat).
#
# Complexity: Time O(n) -- general tree has NO ordering to prune, so you may visit every
#             node (e.g. LCA is the root). NOT O(log n); that instinct is BST-only.
#             Space O(h) recursion stack -> O(log n) balanced, O(n) skewed.
#
# --- Follow-ups ---
#
# (1) If it's a BST: use the ordering. At each node:
#       both p,q > node -> go right;  both < node -> go left;  else node is the LCA (split point).
#     Iterative while-loop => O(h) time, O(1) SPACE (no recursion / no extra storage).
#     O(log n) balanced, O(n) skewed.
#
# (2) Nodes have parent pointers, root NOT given (only p and q):
#     Each node's chain of parents up to root is a linked list; the two chains MERGE at the
#     LCA. This is exactly "intersection of two linked lists." Naive lockstep-up FAILS when
#     p and q are at different depths. Fixes:
#       a) Hash set: walk up from p storing ancestors, then walk up from q until a node is in
#          the set. O(h) time, O(h) space.
#       b) Align depths: count both depths, advance deeper pointer by the diff, then lockstep
#          up together until they meet. O(h) time, O(1) space.
#       c) "Switch heads" trick: a starts at p, b at q; on hitting None redirect a->q, b->p;
#          they meet at the LCA after <= 2 passes. O(h) time, O(1) space.
