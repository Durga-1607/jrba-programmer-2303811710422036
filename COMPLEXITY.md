
# Algorithm Time and Space Complexity

| Algorithm | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| binary_search | O(log n) | O(1) | Divides the search range into half during each iteration. |
| merge_sort | O(n log n) | O(n) | Divides the list and merges the sorted halves. |
| find_duplicates | O(n) | O(n) | Uses sets to track seen IDs and duplicates. |
| top_k_heaviest | O(n log n) | O(n) | Uses merge sort to order all parcels before selecting the top k. |
| shortest_route | O((V + E) log V) | O(V + E) | Uses Dijkstra's algorithm with a priority queue and adjacency list. |

## Notes

- n = Number of items.
- V = Number of vertices (towns).
- E = Number of edges (roads).
- Time complexity describes how execution time grows with input size.
- Space complexity describes how memory usage grows with input size.
