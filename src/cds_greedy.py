"""Two-phase greedy CDS algorithm (Li et al., WCMC 2005)."""

import heapq
from collections import deque
from typing import Dict, Set, List, Tuple


def greedy_dominating_set(adj: Dict[int, Set[int]]) -> Set[int]:
    """Phase 1: greedy dominating set using max-heap with lazy deletion."""
    # Vertex states: WHITE=undominated, GRAY=dominator, BLACK=dominated
    WHITE, BLACK, GRAY = 0, 1, 2
    color = {v: WHITE for v in adj}
    white_count = {v: len(adj[v]) for v in adj}  # Uncovered neighbors per vertex

    # Build max-heap (-count, vertex) for efficient greedy selection
    heap = [(-white_count[v], v) for v in adj]
    heapq.heapify(heap)

    dominating_set: Set[int] = set()

    # Greedy selection: repeatedly pick vertex covering most uncovered neighbors
    while heap:
        neg_count, v = heapq.heappop(heap)

        # Skip stale heap entries (lazy deletion)
        if -neg_count != white_count[v] or color[v] == GRAY:
            continue
        if -neg_count == 0 and color[v] != WHITE:
            continue

        # Add v to dominating set and mark it as dominator
        dominating_set.add(v)
        color[v] = GRAY

        # Mark all WHITE neighbors as BLACK (dominated by v)
        for u in adj[v]:
            if color[u] == WHITE:
                color[u] = BLACK
                # Decrement coverage count for neighbors of u
                for w in adj[u]:
                    if white_count[w] > 0:
                        white_count[w] -= 1
                        # Enqueue updated entry (lazy deletion handles duplicates)
                        heapq.heappush(heap, (-white_count[w], w))

        # Cleanup pass (minimal cost)
        for u in adj[v]:
            if white_count[u] > 0:
                pass

    # Safety: ensure all uncovered vertices become dominators
    for v in adj:
        if color[v] == WHITE:
            dominating_set.add(v)

    return dominating_set


def bfs_shortest_path(adj: Dict[int, Set[int]], sources: Set[int],
                      targets: Set[int]) -> List[int]:
    """Multi-source BFS to find shortest path from sources to any target.
    
    Returns path as list of vertices (empty list if no path exists).
    """
    if not targets:
        return []
    # Initialize parent tracking for each source
    parent = {s: None for s in sources}
    queue = deque(sources)
    
    # BFS: explore neighbors level by level
    while queue:
        v = queue.popleft()
        if v in targets:
            # Reconstruct path from target back to source
            path = []
            cur = v
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path
        for u in adj[v]:
            if u not in parent:
                parent[u] = v
                queue.append(u)
    return []  # No path found


def connected_components(adj: Dict[int, Set[int]], subset: Set[int]) -> List[Set[int]]:
    """Find all connected components in the induced subgraph.
    
    Restricts to vertices in subset and edges between them.
    """
    visited: Set[int] = set()
    components: List[Set[int]] = []
    
    # BFS from each unvisited vertex to find one component
    for v in subset:
        if v in visited:
            continue
        # BFS traversal restricted to subset
        comp: Set[int] = set()
        queue = deque([v])
        visited.add(v)
        while queue:
            cur = queue.popleft()
            comp.add(cur)
            # Only explore neighbors within subset
            for u in adj[cur]:
                if u in subset and u not in visited:
                    visited.add(u)
                    queue.append(u)
        components.append(comp)
    return components


def connect_dominating_set(adj: Dict[int, Set[int]], dom_set: Set[int]) -> Set[int]:
    """Phase 2: connect dominating set components via Steiner nodes.
    
    Iteratively finds shortest paths between disconnected components
    and adds intermediate vertices to create a single connected CDS.
    """
    cds = set(dom_set)  # Working copy of dominating set
    comps = connected_components(adj, cds)

    # Merge components until only one remains
    while len(comps) > 1:
        best_path: List[int] = []
        best_len = float("inf")

        # Find shortest bridge connecting any two components
        for i, comp_i in enumerate(comps):
            # Collect all vertices NOT in component i
            other_vertices = set()
            for j, comp_j in enumerate(comps):
                if j != i:
                    other_vertices |= comp_j
            # BFS from component i to find nearest other component
            path = bfs_shortest_path(adj, comp_i, other_vertices)
            if path and len(path) < best_len:
                best_len = len(path)
                best_path = path

        if not best_path:
            break  # No bridge found (shouldn't happen for connected graphs)

        # Add all intermediate nodes from shortest bridge to CDS
        for node in best_path:
            cds.add(node)

        # Recompute components with updated CDS
        comps = connected_components(adj, cds)

    return cds


def greedy_cds(adj: Dict[int, Set[int]]) -> Set[int]:
    """Full two-phase greedy CDS (Phase 1 + Phase 2)."""
    ds = greedy_dominating_set(adj)
    cds = connect_dominating_set(adj, ds)
    return cds


def is_dominating(adj: Dict[int, Set[int]], dom: Set[int]) -> bool:
    """Check that every vertex is in dom or adjacent to dom."""
    for v in adj:
        if v not in dom and not (adj[v] & dom):
            return False
    return True


def is_connected_set(adj: Dict[int, Set[int]], subset: Set[int]) -> bool:
    """Check that the subgraph induced by subset is connected."""
    comps = connected_components(adj, subset)
    return len(comps) <= 1


def verify_cds(adj: Dict[int, Set[int]], cds: Set[int]) -> bool:
    """Verify that *cds* is indeed a Connected Dominating Set."""
    return is_dominating(adj, cds) and is_connected_set(adj, cds)


# ─── Quick self-test ───────────────────────────────────────────────────────

if __name__ == "__main__":
    from udg import generate_connected_udg

    n, avg_deg = 100, 10
    points, adj = generate_connected_udg(n, avg_deg, seed=42)
    cds = greedy_cds(adj)
    ok = verify_cds(adj, cds)
    print(f"n={n}, |CDS|={len(cds)}, valid={ok}")
