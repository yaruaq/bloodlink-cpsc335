"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {}
    duplicates = []
    reported = set()          

    for record in records:
        k = record[key]
        if k in index:
            if k not in reported:
                reported.add(k)
                duplicates.append(k)
        else:
            index[k] = record  

    return index, duplicates


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    if len(items) <= 1:     # base case: already sorted
        return list(items)  # return a new copy

    mid = len(items) // 2  # middle
    left = merge_sort(items[:mid], key) # left
    right = merge_sort(items[mid:], key) # right

    sorted_items = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):   
            sorted_items.append(left[i])
            i += 1
        else:
            sorted_items.append(right[j])
            j += 1
    sorted_items.extend(left[i:])
    sorted_items.extend(right[j:])

    return sorted_items


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    lo, hi = 0, len(sorted_items)
    while lo < hi:
        mid = (lo + hi) // 2
        if key(sorted_items[mid]) < target:
            lo = mid + 1      # mid is too small, so the answer is to its right
        else:
            hi = mid          # mid might be the answer; keep it in the range
    return lo


# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        a = self._a
        a.append((priority, self._count, item))
        self._count += 1
        i = len(a) - 1
        while i > 0 and a[i][:2] < a[(i - 1) // 2][:2]:   # smaller than parent?
            p = (i - 1) // 2
            a[i], a[p] = a[p], a[i]                         # swap up
            i = p


    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if not self._a:
            raise IndexError("empty heap")
        return (self._a[0][0], self._a[0][2])

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        if not self._a:
            raise IndexError("empty heap")
        a = self._a
        a[0], a[-1] = a[-1], a[0]      # move the smallest to the end, last to the top
        top = a.pop()                  # remove the smallest
        i = 0
        while True:
            small = i
            for c in (2 * i + 1, 2 * i + 2):              # check both children
                if c < len(a) and a[c][:2] < a[small][:2]:
                    small = c
            if small == i:                                 # both children bigger: done
                break
            a[i], a[small] = a[small], a[i]               # swap down
            i = small
        return (top[0], top[2])


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """

    #The negative for the value will make it that the highest value to the weight come first
    sorted_items = merge_sort(items, key=lambda item: -item["value"] / item["weight"])
    chosen_ids = []
    total_value = 0
    total_weight = 0

    for item in sorted_items:
        if total_weight + item["weight"] <= capacity:        #Adding an item that will stay within capacity
            chosen_ids.append(item["id"])                    #Updates the total if the item gets added
            total_value += item["value"]
            total_weight += item["weight"]
    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]        #Created a DP table

    for i in range(1, n + 1):                                #Fills the table one item at a time
        item = items[i - 1]
        weight = item["weight"]
        value = item["value"]
        
        for c in range(capacity + 1):                        #Checks our capacity through every possibility
            dp[i][c] = dp[i - 1][c]
            if weight <= c:
                dp[i][c] = max(dp[i - 1][c], value + dp[i - 1][c - weight])
                
    chosen_ids = []
    total_weight = 0
    c = capacity

    for i in range(n, 0, -1):                              #Works backwards through our items in an optimal solution
        if dp[i][c] != dp[i - 1][c]:
            item = items[i - 1]
            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            c -= item["weight"]
            
    chosen_ids.reverse()
    total_value = dp[n][capacity]                        #Max achievable value
    
    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    visited = {start}            #Keeps track of visited nodes
    distance = {start: 0}        #Stores the distance from our start position
    queue = deque([start])
    
    while queue:
        current = queue.popleft()
        
        for neighbor, weight in graph.get(current, []):
            if blocked_edge is not None:                #Checks whether the currect matches with a blocked_edge
                if (current, neighbor) == blocked_edge or (neighbor, current) == blocked_edge:
                    continue
            if neighbor not in visited:
                visited.add(neighbor)
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)
        
    return distance

def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    dist = {start: 0}
    prev = {start: None}
    
    pq = MinHeap()
    pq.push(0, start)
    
    while len(pq) > 0:             #Continue if there are nodes in the queue
        d, u = pq.pop()            #Remove nodes with a small distance
        if d > dist[u]:            #If entry is too far, we skip
            continue
        
        for v, w in graph.get(u, []):
            new_dist = d + w

            if v not in dist or new_dist < dist[v]:        #Check if it is the first time we have reached
                dist[v] = new_dist                            #or found a short path
                prev[v] = u
                pq.push(new_dist, v)
                
    return dist, prev


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    parent = {}
    rank = {}
    
    for node in nodes:
        parent[node] = node
        rank[node] = 0

def find(node):                        #To find where a node belongs to
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        if root_u == root_v:
            return False

        if rank[root_u] < rank[root_v]:            #We get to put a shorter tree under a taller one
            parent[root_u] = root_v
        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u
        else:                                      #If both trees are the same, we choose one
            parent[root_v] = root_u
            rank[root_u] += 1
        return True       

    sorted_edges = merge_sort(edges, key=lambda edge: edge[2])

    tree_edges = []
    total_cost = 0

    for u, v, cost in sorted_edges:
        if union(u, v):                            #Trying to connect the two nodes together
            tree_edges.append((u, v, cost))
            total_cost += cost

            if len(tree_edges) == len(nodes) - 1:
                break

    return tree_edges, total_cost


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    m = len(pattern)
    n = len(text)
    if m == 0:
        return []

    fail = [0] * m
    k = 0                                    # length of the current matching prefix
    for i in range(1, m):
        while k > 0 and pattern[i] != pattern[k]:
            k = fail[k - 1]                  # fall back to a shorter prefix
        if pattern[i] == pattern[k]:
            k += 1
        fail[i] = k

    matches = []
    k = 0                                    # how many pattern chars currently match
    for i in range(n):
        while k > 0 and text[i] != pattern[k]:
            k = fail[k - 1]                  # mismatch: reuse what already matched
        if text[i] == pattern[k]:
            k += 1
        if k == m:                           # full match ending at i
            matches.append(i - m + 1)
            k = fail[k - 1]                  # keep going, so overlaps are found
    return matches


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    if len(stops) == 0:                         # no tour stay at start
        return ([start], 0)

    best_order = None
    best_cost = None
    for perm in permutations(stops):            # runs every different order of stops
        order = [start] + list(perm)            # sets the tour to always be at the start
        cost = tour_cost(order, dist)           # includes the trip back to start
        if best_cost is None or cost < best_cost:
            best_order = order                  # new best tour
            best_cost = cost

    return (best_order, best_cost)


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    if len(stops) == 0:
        return ([start], 0)
    
    #We get our nearest neighbor
    order = [start]
    unvisited = list(stops)
    current = start

    while len(unvisited) > 0:
        nearest = unvisited[0]
        for stop in unvisited:            #Check distance from the current to each unvisited stop
            if dist[current][stop] < dist[current][nearest]:
                nearest = stop

        order.append(nearest)            #Add closest stop to our route
        unvisited.remove(nearest)        #Removes the stop from unvisited
        current = nearest
        
    #The 2-opt
    improved = True
    while improved:
        improved = False
        best_cost = tour_cost(order, dist)
        best_order = order
        
        for i in range(1, len(order) - 1):      #Starting at 1, since 0 is the start
            for j in range(i + 1, len(order)):  #Possible ending for the route
                new_order = order[:]                            #Creates a copy of the current
                new_order[i:j+1] = reversed(new_order[i:j+1])   #Reverse the the route between i and j; a different visiting order

                new_cost = tour_cost(new_order, dist)       #Calculate our new route cost
                
                if new_cost < best_cost:            #Check if reverse is better
                    best_cost = new_cost
                    best_order = new_order
            if best_cost < tour_cost(order, dist):
                order = best_order
                improved = True
                
    return (order, tour_cost(order, dist))


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
