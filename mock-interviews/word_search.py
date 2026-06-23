"""
Mock Interview — Whiteboarding Round

PROMPT:

You're given a 2D grid of single characters (a board) and a target word.
Determine whether the word can be spelled out by a path through the grid.

Rules for a valid path:
- You start at any cell.
- From a cell you may move to a horizontally or vertically adjacent cell
  (up / down / left / right — NOT diagonally).
- Each cell may be used at most ONCE within a single word's path.

Return True if the word exists in the grid under these rules, otherwise False.

Example:

    board = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E'],
    ]

    word = "ABCCED"  ->  True
        (A(0,0) -> B(0,1) -> C(0,2) -> C(1,2) -> E(2,2) -> D(2,1))

    word = "SEE"     ->  True
    word = "ABCB"    ->  False
        (the only B is used already, can't reuse the same cell)
"""

def isWordOnBoard(grid List[List[str]], word str) -> bool :
    visited = set()
    directions = [[0,1],[1,0],[-1,0], [0,-1]]
    rows, cols = len(grid), len(grid[0])

    def dfs(row, col, index):

        if (row,col) in visited:
            return False

        if (row < 0 or col < 0 or row >= rows or col >= cols):
            return False
        letter = grid[row][col]
        if letter != word[index]:
            return False
        index += 1
        if index == len(word):
            return True
        
        visited.add((row,col))

        for diff_x, diff_y in directions:
            nei_x, nei_y = row + diff_x, col + diff_y
            if dfs(nei_x, nei_y, index): 
                return True

        visited.remove((row,col))
        return False
    
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == word[0]:
                if dfs(i, j, 0):
                    return True

    return False


# =====================================================================
# SESSION SUMMARY — "Word Search" (Grid DFS + Backtracking)   2026-06-23
# =====================================================================
#
# OUTCOME
#   Correct DFS-with-backtracking solution. Approach and the key
#   backtracking insight were solid; the gap this round was (a) several
#   first-pass implementation bugs and (b) the time-vs-space complexity
#   distinction, which needed real untangling.
#
# STRENGTHS
#   - Approach up front: identified DFS from every matching start cell,
#     directions list, visited set — unprompted.
#   - Nailed the crux: explained WHY you must un-mark a cell on backtrack
#     (so other paths can reuse it). This is the #1 thing people miss here.
#   - Good instincts on follow-ups: in-place '#' sentinel to drop the
#     visited set to O(1) extra space.
#   - Got the negative-index / bounds-before-access ordering right.
#
# WEAKNESSES (recurring precision + complexity themes)
#   - First-pass bugs clustered again:
#       * directions literal missing a comma: [[0,1][1,0],...]
#       * stored lists in a set (unhashable) -> needed tuples (row,col);
#         took an extra pass to fix even after being pointed at it
#       * recursive call dropped the return value AND the index arg:
#         `dfs(nei_x, nei_y)` -> `if dfs(nei_x, nei_y, index): return True`
#       * fell off the end instead of `return False`
#   - COMPLEXITY (the big one this session):
#       * Time: first said O(N*M), then O(N*M*L). Correct is O(N*M*4^L) —
#         one DFS explores a tree of depth L with branching ~4, i.e.
#         EXPONENTIAL in L, not one path of length L.
#       * Space: confused time with space (said O(L)^4). Correct is O(L):
#         siblings are explored sequentially and their frames are freed,
#         so only ONE root-to-leaf path is live at a time.
#       * Rule to internalize: branching factor blows up TIME (#paths);
#         SPACE is just the depth of the single deepest path.
#
# WORTH REMEMBERING
#   - Grid DFS + backtracking template: bounds check -> visited/char check
#     -> mark -> recurse 4 dirs (propagate True) -> UN-mark -> return False.
#   - Many strings + shared prefixes => TRIE. "Word Search II" = build a
#     Trie of all words, DFS the grid once walking the Trie in lockstep;
#     shared prefixes are explored only once.
#   - O(1)-space trick: overwrite the cell with a sentinel, restore after.
#
# ACTION ITEMS
#   1. For any recursive search, state TIME as (branching)^(depth) and
#      SPACE as (depth) — separately — before coding.
#   2. Reflex: coordinates in a set/dict must be tuples, not lists.
#   3. Reflex: a recursive search must PROPAGATE its child's True up
#      (`if recurse(...): return True`), not discard it.

