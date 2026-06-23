# Mock Interview — Build Order
#
# You are building a system that compiles software projects. Each project may
# depend on other projects being built first. You are given:
#
#   - projects: a list of project names (strings)
#   - dependencies: a list of pairs [a, b], meaning project `a` must be built
#     BEFORE project `b` (i.e. `b` depends on `a`)
#
# Return a valid build order: an ordering of all projects such that every
# project appears only after all the projects it depends on.
#
# If no valid build order exists, return an empty list.
#
# Example 1:
#
#   projects = ["a", "b", "c", "d", "e", "f"]
#   dependencies = [
#       ["a", "d"],   # a must come before d
#       ["f", "b"],   # f must come before b
#       ["b", "d"],   # b must come before d
#       ["f", "a"],   # f must come before a
#       ["d", "c"],   # d must come before c
#   ]
#
#   One valid output: ["e", "f", "a", "b", "d", "c"]
#   (Multiple valid orderings may exist — any correct one is acceptable.)
#
# Example 2:
#
#   projects = ["a", "b"]
#   dependencies = [["a", "b"], ["b", "a"]]
#
#   Output: []   # a depends on b and b depends on a — impossible

def getValidBuildOrder(projects List[str], dependencies List[List[str]] ) -> List[str]:
    
    #1. build the adjacency list
``` #2. DFS in post order (visit all descendents first), since, we visit the depencies first, we dont need to reverse.
    adjList = collections.defaultdict(List)
    visited = set()
    visiting = set()
    validBuildOrder = []

    for prereq, course in dependencies:
        adjList[course].append(prereq)

    def dfs(node):
        if node in visited:
            return True
        if not node:
            return False
        if node in visiting:
            return False
        visiting.add(node)
        
        
        for prereq in adjList[node]:
            if not dfs(prereq):
                return False

        visited.add(node)
        visiting.remove(node)
        validBuildOrder.append(node)
        return True

    for project in projects:
        if not dfs(project):
            return []
    
        
    return validBuildOrder

# --- Session Notes ---
#
# Problem: Topological sort (build order) on a directed graph.
#
# DFS approach (what we implemented):
#   - Build adjacency list. Edge direction matters:
#       dependent -> prerequisite  =>  post-order DFS gives prereqs first, NO reverse needed
#       prerequisite -> dependent  =>  must reverse the result at the end
#   - THREE states are required for cycle detection (a plain visited set is NOT enough):
#       visited  = fully processed (return True, skip)
#       visiting = currently on the recursion stack (if seen again -> CYCLE -> return False)
#   - CRITICAL ordering inside dfs(node):
#       1. if node in visited:  return True      # already placed
#       2. if node in visiting: return False     # cycle
#       3. visiting.add(node)                    # add AFTER the checks, not before
#       4. recurse on neighbors (abort if any returns False)
#       5. visiting.remove(node); visited.add(node); result.append(node); return True
#   - Must kick off dfs() from EVERY project (disconnected components, e.g. "e", get missed otherwise).
#   - Empty-adjacency branch is redundant: an empty for-loop falls through to the post-order append.
#
# Complexity: Time O(V + E)  (each vertex once, each edge once total -- NOT V*E).
#             Space O(V + E) (adj list) + O(V) recursion stack.
#             DFS recursion can stack-overflow on long chains (~1e5 deep) -> prefer Kahn's BFS at scale.
#
# Kahn's algorithm (BFS) -- the other approach, worth knowing:
#   - Track in-degree per node; seed queue with all in-degree-0 nodes.
#   - Pop, append to order, decrement neighbors' in-degrees, enqueue any that hit 0.
#   - Cycle iff len(order) < num_projects (cycle nodes never reach in-degree 0).
#
# Follow-ups:
#   - Min build "rounds" with parallelism = level-order Kahn's (drain one full level per round).
#     Answer = length of the longest dependency chain (the critical path).
#   - Incrementally adding edges + "does this create a cycle?": Union-Find (DSU), ~O(alpha(n)) per op.
#     Caveat: plain DSU is for UNDIRECTED graphs; directed incremental cycle detection needs an
#     online topological ordering algorithm (e.g. Pearce-Kelly).
            


    


    
        


