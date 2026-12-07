import heapq
def binary_search(sorted_items, target):
    """Find target in a sorted list and return its index, or -1."""
    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2

        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# AI-assisted (ChatGPT), checked and tested by me.
def merge_sort(items, key=None):
    """Return a new stable list sorted in ascending order."""
    if key is None:
        key = lambda item: item

    if len(items) <= 1:
        return items.copy()

    middle = len(items) // 2

    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

# AI-assisted (ChatGPT), checked and tested by me.
def find_duplicates(ids):
    """Return duplicate IDs once each, in alphabetical order."""
    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    return sorted(duplicates)

# AI-assisted (ChatGPT), checked and tested by me.
def top_k_heaviest(parcels, k):
    """Return the k heaviest parcel IDs, with ID ascending for ties."""
    if k <= 0:
        return []

    ordered = merge_sort(parcels, key=lambda p: (-p[1], p[0]))

    return [parcel_id for parcel_id, weight in ordered[:k]]

# AI-assisted (ChatGPT), checked and tested by me.
def build_graph(rows):
    """Build an undirected weighted graph from road records."""
    graph = {}

    for town_a, town_b, km in rows:
        if town_a not in graph:
            graph[town_a] = {}

        if town_b not in graph:
            graph[town_b] = {}

        graph[town_a][town_b] = km
        graph[town_b][town_a] = km

    return graph
# AI-assisted (ChatGPT), checked and tested by me.
def shortest_route(graph, start, end):
    """Return the shortest distance and route using Dijkstra's algorithm."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")
    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    distances = {start: 0}
    previous = {}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_town = heapq.heappop(priority_queue)

        if current_distance != distances[current_town]:
            continue

        if current_town == end:
            break

        for neighbor, distance in graph[current_town].items():
            new_distance = current_distance + distance

            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                previous[neighbor] = current_town
                heapq.heappush(priority_queue, (new_distance, neighbor))

    if end not in distances:
        return None, []

    route = []
    current_town = end

    while current_town != start:
        route.append(current_town)
        current_town = previous[current_town]

    route.append(start)
    route.reverse()

    return distances[end], route