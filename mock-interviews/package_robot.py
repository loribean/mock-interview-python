"""
Mock Interview — Whiteboarding Round

PROMPT:

A warehouse has a single robot that processes packages. The packages are
organized into piles, given as a list where each number is how many packages
are in that pile:

    piles = [3, 6, 7, 11]

The robot works in 1-hour shifts. In each hour, it picks ONE pile and processes
up to `speed` packages from it (where `speed` is a fixed number of packages per
hour). If the chosen pile has fewer than `speed` packages left, it finishes that
pile for the hour and then just waits out the rest of the hour — it does NOT
move on to another pile in the same hour.

The warehouse must have all piles fully processed within `h` hours (you're
guaranteed h >= number of piles, so it's always possible).

Given the list of piles and the number of hours `h`, return the MINIMUM
processing speed (packages per hour) that still lets the robot finish all piles
within `h` hours.

Example:
    piles = [3, 6, 7, 11], h = 8   ->   answer is 4

(At speed 4: pile 3 takes 1 hour, pile 6 takes 2 hours, pile 7 takes 2 hours,
pile 11 takes 3 hours — total 8 hours. Any slower than 4 would take more than
8 hours.)
"""

def minProcessingSpeed(piles List[int], h int) -> int:

    low, high = 1,max(piles)

    def isRateFeasible(rate):
        hours = h

        for package in piles:
            hours -= ceil(package/rate)
            if hours < 0:
                return False
        return True

    while low < high:
        mid = (low+high)//2

        if isRateFeasible(mid):
            high = mid
        else:
            low = mid + 1
        
    return low


# =====================================================================
# SESSION SUMMARY — "Package Robot" (Binary Search on the Answer)  2026-06-23
# =====================================================================
#
# OUTCOME
#   Correct O(n log(max)) solution. Recognized "binary search on the
#   answer" (Koko) instantly, and — notably — handled the binary-search
#   boundaries far more cleanly than in earlier sessions after one round
#   of feedback. Excellent grasp of the monotonicity concept.
#
# STRENGTHS
#   - Pattern recognition: named it as Koko / binary-search-on-answer up
#     front; self-corrected the needless sort (only max() is needed).
#   - Correct search range [1, max(piles)] with justification.
#   - Feasibility helper: right idea (sum of ceil(pile/rate), compare to h),
#     and the per-pile ceil reflects the "idle rest of hour" rule.
#   - Conceptual depth: explained WHY binary search is valid here —
#     feasibility is MONOTONIC in speed (F...F,T...T, flips once). Gave a
#     sharp example of what breaks if the predicate isn't monotonic.
#
# WEAKNESSES (recurring boundary/precision themes — but improving)
#   - First draft had the classic cluster, all in the known weak spots:
#       * loop condition reversed: `while low > high` (should be `<`)
#       * variable-name drift: declared low/high but assigned left/right
#       * feasibility boundary: `return hours > 0` rejected the exact-fit
#         case (h used exactly) — should be >= 0, or just `return True`.
#   - These are the same inequality-direction / off-by-one issues flagged
#     before. Improvement: fixed all three correctly in ONE retry.
#
# WORTH REMEMBERING
#   - "Binary search on the answer" template:
#       lo, hi = min_possible, max_possible
#       while lo < hi:
#           mid = (lo + hi) // 2
#           if feasible(mid): hi = mid       # keep mid, it may be the answer
#           else:             lo = mid + 1   # mid impossible, exclude it
#       return lo
#   - You're not searching a sorted array — you're searching a MONOTONIC
#     PREDICATE over a conceptual range. Recognize it when the answer has a
#     min/max and "is X achievable?" gets easier/harder as X moves one way.
#   - Per-item ceil vs. total ceil: the "can't combine piles within an hour"
#     rule is exactly why you round each pile up individually.
#
# ACTION ITEMS
#   1. Memorize the lo<hi / hi=mid / lo=mid+1 / return lo template cold —
#      it removes the boundary guessing that keeps recurring.
#   2. Before running a binary search, state the monotonic predicate in one
#      sentence ("feasible(speed) becomes True once speed >= answer").
#   3. Keep variable names consistent the first time (lo/hi everywhere).
