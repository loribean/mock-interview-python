"""
Mock Interview — Whiteboarding Round

PROMPT:

A ride-sharing app has a rider standing at the origin (0, 0). There are many
available drivers scattered around the city, each given as their (x, y)
coordinate on a grid:

    drivers = [(1, 3), (-2, 2), (5, 8), (0, 1), (3, -1)]

The app wants to show the rider the `k` closest drivers, measured by straight-
line (Euclidean) distance from the origin.

Write a function that takes the list of driver coordinates and an integer `k`,
and returns a list of the `k` closest drivers' coordinates.

For example, with the drivers above and k = 2, the two closest to the origin
are (0, 1) and (-2, 2), so the function would return them (in any order).

You may assume k is always between 1 and the number of drivers, and that no two
drivers are at the exact same distance (no ties to worry about).
"""
def nearestDrivers(drivers List[Tuple[int, int]], k int) -> List[Tuple[int, int]]:
    heap = []

    for driver in drivers:
        dist = driver[0] ** 2 + driver[1] ** 2
        heapq.heappush(heap, [-dist, driver]) 
        if len(heap) > k:
            heapq.heappop(heap)

    res = [x[1] for x in heap]
    return res


# =====================================================================
# SESSION SUMMARY — "Nearest Drivers" (K Closest / Heap)   2026-06-23
# =====================================================================
#
# OUTCOME
#   Reached a correct O(n log k) heap solution. Strong optimization
#   instincts; implementation precision improved vs. the prior session
#   (both code bugs fixed correctly on the FIRST retry).
#
# STRENGTHS
#   - Optimization up front: dropped sqrt (monotonic), chose a size-k
#     max-heap over sorting, stated O(n log k) vs O(n log n) and why the
#     heap wins when k << n.
#   - Right idiom: negate distances to simulate a max-heap with heapq.
#   - Faster bug recovery than past sessions.
#   - Distributed follow-up: reached "local top-k -> merge" with one nudge.
#
# WEAKNESSES (recurring themes to keep drilling)
#   - Plan-vs-code gap: said "store negated" but first wrote
#     heappush(heap, [dist, driver]) with NO negation -> silently keeps
#     the FARTHEST. Right idea in head, code drifted from it.
#   - Tuple-vs-sum slip: wrote `driver[0]**2, driver[1]**2` (a tuple)
#     instead of `... + ...` (the sum).
#   - Selection algos not reflexive: couldn't recall Quickselect for
#     "beat O(n log k)"; guessed bucket sort.
#   - Distributed default was "centralize everything" (ship all data to
#     one orchestrator) before being nudged to push work to the edge.
#
# WORTH REVIEWING
#   - Quickselect: O(n) avg selection; recurse only the side holding the
#     answer; random pivot to avoid O(n^2); mutates input, result unsorted.
#   - Heap vs Quickselect: heap for streaming / huge n / hold only k;
#     quickselect for in-memory, average-case speed.
#   - Tiebreaker idiom: push (-dist, counter, payload) so equal keys never
#     force a comparison on a non-comparable payload.
#   - Distributed top-k: each shard sends its local top-k; orchestrator
#     merges (#shards x k) candidates -> ~1000 entries, not a billion.
#
# ACTION ITEMS
#   1. Re-read each line against the sentence you said out loud
#      (esp. sign/negation, sum vs tuple).
#   2. Memorize Quickselect's partition loop well enough to write cleanly.
#   3. For "huge data / many machines": push work to the edge, send
#      summaries up, merge -- don't centralize raw data.
