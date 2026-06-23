# Mock Interview — Conference Rooms
#
# You are given a list of meetings for a single day. Each meeting is represented
# as a pair [start, end], where `start` and `end` are integers (e.g. minutes
# since midnight), and start < end.
#
# A meeting that ends at time `t` and another that starts at time `t` do NOT
# conflict — the room is free again exactly at the end time.
#
# Return the minimum number of conference rooms required to host all the
# meetings without any scheduling conflicts.
#
# Example 1:
#
#   meetings = [[0, 30], [5, 10], [15, 20]]
#   Output: 2
#   (The [0,30] meeting overlaps with both [5,10] and [15,20],
#    so at peak you need 2 rooms.)
#
# Example 2:
#
#   meetings = [[7, 10], [2, 4]]
#   Output: 1
#   (They don't overlap, so one room is reused.)
#
# Example 3:
#
#   meetings = [[1, 5], [2, 6], [3, 7], [4, 8]]
#   Output: 4
#   (All four overlap at time 4, so you need 4 rooms.)

def minMeetingRooms(meetings List[List[int]]) -> int:
    meetings.sort(key=lambda x:x[0])
    
    roomsHeap = []

    for start_time, end_time in meetings:
        heapq.heappush(roomsHeap, end_time)
        earliestEnding = roomsHeap[0]
        if start_time >= earliestEnding:
            heapq.heappop(roomsHeap)

    return len(roomsHeap)



# --- Session Notes ---
#
# Problem: Minimum number of conference rooms for overlapping meetings.
# Note: a meeting ending at t and one starting at t do NOT conflict (end is exclusive).
#
# Key insight: process meetings in START order; for each new meeting, only the
# room that frees up EARLIEST matters. If new.start >= earliest_end -> reuse it,
# else -> need a new room. "Earliest end among occupied rooms" => MIN-HEAP of end times.
#
# Heap solution (count only):
#   meetings.sort(key=lambda m: m[0])      # sort by START (not end!)
#   heap = []                              # end times
#   for start, end in meetings:
#       heapq.heappush(heap, end)          # push first -> heap never empty, no guard needed
#       if start >= heap[0]:               # earliest room is free -> reuse
#           heapq.heappop(heap)
#   return len(heap)
#   - Heap size is monotonic non-decreasing (each step: +1, or push+pop = net 0),
#     so the FINAL size == the PEAK size == the answer (no separate max tracking).
#   - Watch the two early-bug traps: sort key x[0] vs x[1], and the >= vs <= direction.
#
# Complexity: Time O(n log n) (sort + n heap ops). Space O(n) (heap, worst case all overlap).
#
# --- Follow-ups ---
#
# (1) Sweep-line / chronological, NO heap:
#     Sort starts[] and ends[] separately. Two pointers; for each start:
#       if starts[s] < ends[e]: rooms += 1   (overlap -> new room)
#       else:                   e += 1        (a room freed -> reuse, rooms unchanged)
#     Answer = peak rooms. Same O(n log n). ends[e] plays the role the heap root did.
#
# (2) Assign each meeting a specific room NUMBER (reuse lowest-numbered free room):
#     Need TWO heaps -- one heap can only be sorted one way:
#       busy = (end_time, room_id)  -> ordered by end_time: "has a room freed yet?"
#       free = room_id              -> ordered by id:       "which freed room to reuse?"
#     Why not rely on tuple (end_time, room_id) tiebreaker alone? The id only breaks
#     ties when end_times are EQUAL; rooms freeing at different times are ordered by
#     time, so the lowest id never surfaces. Different orderings => different heaps.
#
#     meetings.sort(key=lambda m: m[0])
#     busy, free, next_room, assignment = [], [], 0, {}
#     for start, end in meetings:
#         while busy and busy[0][0] <= start:        # free everything that's ended
#             _, rid = heapq.heappop(busy); heapq.heappush(free, rid)
#         if free: rid = heapq.heappop(free)         # reuse lowest-numbered free room
#         else:    rid = next_room; next_room += 1   # all busy -> allocate new room
#         heapq.heappush(busy, (end, rid)); assignment[(start, end)] = rid
#     return next_room        # == min rooms (only increments at a new concurrency peak)
