"""
Mock Interview — Whiteboarding Round

PROMPT:

You're given a list of integers representing the daily high temperature (in
degrees) for a city, in chronological order. For example:

    temps = [73, 74, 75, 71, 69, 72, 76, 73]
    

For each day, you want to know how many days you would have to wait until a
warmer day — that is, a future day with a strictly higher temperature than the
current day.

Return a list `answer` of the same length, where answer[i] is the number of
days you have to wait after day i to get a warmer temperature. If there is no
future day for which this is possible, put 0 in that position.

For the example above, the expected output is:

    [1, 1, 4, 2, 1, 1, 0, 0]

(On day 0 the temp is 73; the next day (day 1) is 74 which is warmer, so you
wait 1 day. On day 2 the temp is 75; the next warmer day is day 6 (76), so you
wait 4 days. The last two days have no warmer future day, so they're 0.)

Write a function that produces this list.
"""

from typing import List


# ----- YOUR SOLUTION (corrected syntax, logic unchanged) -----
def warmerDays(temperatures: List[int]) -> List[int]:
    stack = []
    stack.append([0, temperatures[0]])
    res = [0] * len(temperatures)

    for i in range(1, len(temperatures)):
        current = temperatures[i]

        while stack and current > stack[-1][1]:
            top = stack.pop()
            res[top[0]] = i - top[0]

        stack.append([i, current])

    return res


# =====================================================================
# FEEDBACK — bugs we fixed while pairing (your recurring weak spots)
# =====================================================================
#
# 1. ANCHORING ON A REMEMBERED PATTERN
#    You committed to "prefix/suffix max" and held on after it was shown
#    not to answer the question. prefix/suffix = an AGGREGATE over a range
#    (max/sum/product). This asks for the FIRST element to the right that
#    beats current -> that's a monotonic-stack problem.
#    HABIT: restate the required OUTPUT in one sentence before picking a
#    template.
#
# 2. IMPLEMENTATION PRECISION (~5 bugs in 12 lines)
#    a) distance = i - top[0]   (NOT i - top[0] + 1)
#    b) current = temperatures[i]   (you wrote temperatures[0])
#    c) `while stack and current > ...`   (empty-stack guard was missing)
#    d) top[0]   vs   [top][0]   ([top] makes a NEW list, so [top][0] == top)
#    e) valid signature: def f(t: List[int]) -> List[int]:
#
# 3. INEQUALITY DIRECTION (came back on follow-up 2)
#    You flipped the pop test. Always sanity-check `<` vs `<=` / `>` vs `>=`
#    on ONE concrete input before moving on.
#
# Trace that proves it works on the example:
#   temps = [73, 74, 75, 71, 69, 72, 76, 73]
#   i=1(74): pop[0,73]->res[0]=1
#   i=2(75): pop[1,74]->res[1]=1
#   i=3(71): push
#   i=4(69): push
#   i=5(72): pop[4,69]->res[4]=1, pop[3,71]->res[3]=2
#   i=6(76): pop[5,72]->res[5]=1, pop[2,75]->res[2]=4
#   i=7(73): push
#   res = [1, 1, 4, 2, 1, 1, 0, 0]   ✓
#
#
# =====================================================================
# FOLLOW-UP 1 — O(1) EXTRA SPACE (no stack, reuse res as jump pointers)
# =====================================================================
#
# Idea: fill res RIGHT-TO-LEFT. The answers you already computed tell you
# how far to "jump" instead of stepping one day at a time.
#
# Why the jump is valid: if day j is NOT warmer than day i, then every day
# strictly between j and j's-own-next-warmer-day is also <= temps[j] <= temps[i].
# So none of them can be i's answer either -> skip the whole stretch with res[j].
#
def warmerDays_O1(temperatures: List[int]) -> List[int]:
    n = len(temperatures)
    res = [0] * n
    for i in range(n - 2, -1, -1):      # last day already 0
        j = i + 1
        while True:
            if temperatures[j] > temperatures[i]:
                res[i] = j - i           # found the next warmer day
                break
            if res[j] == 0:
                res[i] = 0               # j has none ahead -> neither does i
                break
            j += res[j]                  # JUMP straight past j's resolved block
    return res
# Time: still ~O(n) (each jump skips an already-resolved block). Space: O(1)
# beyond the output array.
#
#
# =====================================================================
# FOLLOW-UP 3 — CIRCULAR ARRAY (after the last day, wrap back to day 0)
# =====================================================================
#
# Checking only temps[0] on the last iteration is NOT enough: there can be
# several unresolved days at the end, each wrapping to a different place.
# e.g. [2, 5, 1, 3] circular -> last day 3 wraps forward to 5 (index 1).
#
# Trick: walk the array TWICE using i % n. One full extra pass is enough,
# because any next-greater element (if it exists) is within one wrap.
# On the 2nd pass you only RESOLVE popped days; don't push duplicates.
#
def warmerDays_circular(temperatures: List[int]) -> List[int]:
    n = len(temperatures)
    res = [0] * n
    stack = []                           # holds indices, decreasing temps
    for k in range(2 * n):
        i = k % n
        while stack and temperatures[i] > temperatures[stack[-1]]:
            j = stack.pop()
            res[j] = (i - j) % n         # %n turns a wrap into the right distance
        if k < n:                        # only push real (first-pass) indices
            stack.append(i)
    return res
# Anything still on the stack after both passes never finds a warmer day -> 0.

