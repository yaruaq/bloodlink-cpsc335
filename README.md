BloodLink is a blood bank simulation project.

This project looks up barcodes, uses a shipping queue for the soonest expiration, packs a courier cooler, shows which hospital would be cut off, if a link fails, and the delivery loop of the courier.

It would start using a hash to find duplicate records and lookup IDs through our build_index. It would have a binary search and a sorting function to go through records by time. We would use a priority queue for the most urgent item that there is. We would then see a difference between greedy (filling a cooler by best units of weight) versus dynamic programming (best possible choice for filling a cooler). Different graphs would be shown using three different methods (BFS, Dijkstra, and Kruskal) for the faster route or the cheapest network. We would then use a kmp_search to find keywords in messages and we would check the difference between brute force and the heuristics for finding the shortest route.



<img width="1217" height="687" alt="Screen Shot 2026-11-30 at 10 40 35 PM" src="https://github.com/user-attachments/assets/d98c341b-a7e8-4966-b730-0f5d21f1c0f8" />
