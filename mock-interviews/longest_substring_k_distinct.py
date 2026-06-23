# Mock Interview — Longest Substring with At Most K Distinct Characters
#
# Given a string `s` and an integer `k`, return the length of the longest
# substring of `s` that contains AT MOST `k` distinct characters.
#
# A substring is a contiguous sequence of characters within the string.
#
# Example 1:
#
#   s = "eceba", k = 2
#   Output: 3
#   Explanation: The substring "ece" has 2 distinct characters and length 3.
#                ("eceb" would have 3 distinct chars, which exceeds k=2.)
#
# Example 2:
#
#   s = "aa", k = 1
#   Output: 2
#   Explanation: The substring "aa" has 1 distinct character and length 2.
#
# Example 3:
#
#   s = "abcadcacacaca", k = 3
#   Output: 11
#   Explanation: The substring "cadcacacaca" has 3 distinct chars {a, c, d}.

def getLongestSubstring(s str, k int) -> int:
    if not s:
     return 0

    curr_dict = collections.defaultdict(int)

    start = 0
    end = 0
    max_count = 0

    for end in range(len(s)):
        curr_dict[s[end]] += 1
        while len(curr_dict) > k:
           curr_dict[s[start]] -= 1
           if curr_dict[s[start]] == 0:
              del curr_dict[s[start]] 
           start += 1
           
        max_count = max(max_count, (end-start+1))
    
    return max_count

# --- Session Notes ---
#
# Problem: Longest substring with AT MOST k distinct characters. Dynamic sliding window.
#
# Canonical template (memorize this shape -- avoids off-by-one / out-of-bounds bugs):
#   curr = collections.defaultdict(int)
#   start = max_count = 0
#   for end in range(len(s)):          # for-loop OWNS the right pointer; no manual end += 1
#       curr[s[end]] += 1
#       while len(curr) > k:           # shrink from the left while constraint violated
#           curr[s[start]] -= 1
#           if curr[s[start]] == 0:    # DELETE on zero -> this is how distinct count drops
#               del curr[s[start]]
#           start += 1
#       max_count = max(max_count, end - start + 1)   # update AFTER shrink (valid window only)
#   return max_count
#
# Key lessons / bugs hit this session:
#   - Use a HASHMAP (char -> count), NOT a set. Shrinking needs counts: a char may still be
#     in the window after start passes one occurrence. Only truly gone when count hits 0.
#   - Delete the key when its count reaches 0 -- that's what makes len(curr) the distinct count.
#   - Don't pre-add s[0] before the loop AND add it again at end=0 -> double-count bug:
#     a single-occurrence char's phantom count never hits 0, permanently eating a k-slot.
#   - Update max only after the shrink loop, so you never measure an invalid (>k) window.
#
# Complexity: Time O(n). The nested while is amortized O(n): `start` only moves forward and
#             never resets, so total inner iterations <= n across the whole run (not n^2).
#             Space O(k) general (dict <= k+1 keys); O(1) if alphabet fixed (e.g. a-z).
#
# --- Follow-ups ---
#
# (1) LONGEST substring with EXACTLY k distinct:
#     Just guard the update: `if len(curr) == k: max_count = max(max_count, end-start+1)`.
#     Works because the maximal <=k window ending at `end`, when it has exactly k distinct,
#     IS the longest exactly-k substring ending there.
#
#     NOTE - different question: COUNTING substrings with exactly k distinct uses the identity
#       exactly(k) = atMost(k) - atMost(k-1)
#     where atMost() sums (end - start + 1) per end (every subarray ending at `end` with a
#     left edge in [start, end] is valid). The subtraction works because cumulative COUNTS
#     telescope -- but LENGTHS don't, so this trick does NOT apply to the longest-length version.
#
# (2) Restrict to lowercase a-z -> optimize space:
#     Replace dict with a fixed int[26] (index = ord(c) - ord('a')), and track a separate
#     `distinct` counter: ++ when a slot goes 0->1, -- when it goes 1->0. Constraint: distinct > k.
#     Space becomes O(1) (fixed 26-element array, independent of input size).
        