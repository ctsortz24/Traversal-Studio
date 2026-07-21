from collections import deque


def make_search_result(
    algorithm,
    start,
    target,
    found,
    path,
    visited_order,
    cost=None
):
    return {
        "algorithm": algorithm,
        "start": start,
        "target": target,
        "found": found,
        "path": path,
        "visited_order": visited_order,
        "cost": cost
    }


def reconstruct_path(previous, start, target):
    if target not in previous:
        return []

    path = []
    current = target

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if not path or path[0] != start:
        return []

    return path


def bfs_steps(graph_model, start, target):
    visited = {start}
    visited_order = []
    previous = {start: None}
    queue = deque([start])

    yield {
        "action": "discover",
        "node": start,
        "queue": list(queue),
        "visited": visited_order.copy()
    }

    while queue:
        current = queue.popleft()
        visited_order.append(current)

        yield {
            "action": "visit",
            "node": current,
            "queue": list(queue),
            "visited": visited_order.copy()
        }

        if current == target:
            path = reconstruct_path(
                previous,
                start,
                target
            )

            yield {
                "action": "search_complete",
                "result": make_search_result(
                    algorithm="BFS",
                    start=start,
                    target=target,
                    found=True,
                    path=path,
                    visited_order=visited_order.copy()
                )
            }

            return

        for neighbor in graph_model.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                previous[neighbor] = current
                queue.append(neighbor)

                yield {
                    "action": "discover",
                    "node": neighbor,
                    "from": current,
                    "queue": list(queue),
                    "visited": visited_order.copy()
                }

    yield {
        "action": "search_complete",
        "result": make_search_result(
            algorithm="BFS",
            start=start,
            target=target,
            found=False,
            path=[],
            visited_order=visited_order.copy()
        )
    }


def dfs_steps(graph_model, start, target):
    visited = set()
    visited_order = []
    previous = {start: None}
    stack = [start]

    yield {
        "action": "discover",
        "node": start,
        "stack": list(stack),
        "visited": visited_order.copy()
    }

    while stack:
        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        yield {
            "action": "visit",
            "node": current,
            "stack": list(stack),
            "visited": visited_order.copy()
        }

        if current == target:
            path = reconstruct_path(
                previous,
                start,
                target
            )

            yield {
                "action": "search_complete",
                "result": make_search_result(
                    algorithm="DFS",
                    start=start,
                    target=target,
                    found=True,
                    path=path,
                    visited_order=visited_order.copy()
                )
            }

            return

        neighbors = list(
            graph_model.get_neighbors(current)
        )

        for neighbor in reversed(neighbors):
            if neighbor not in visited:
                if neighbor not in previous:
                    previous[neighbor] = current

                stack.append(neighbor)

                yield {
                    "action": "discover",
                    "node": neighbor,
                    "from": current,
                    "stack": list(stack),
                    "visited": visited_order.copy()
                }

    yield {
        "action": "search_complete",
        "result": make_search_result(
            algorithm="DFS",
            start=start,
            target=target,
            found=False,
            path=[],
            visited_order=visited_order.copy()
        )
    }