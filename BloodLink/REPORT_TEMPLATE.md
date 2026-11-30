# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: BloodLink
- Student A (Parts 1, 2, 3, 7):
- Student B (Parts 4, 5, 6): Yarua Quintanilla
- Why we chose this project (2-3 sentences):

## 2. Links
- Live app (Streamlit Community Cloud): https://localhost:8501
- GitHub repository: https://github.com/yaruaq/bloodlink-cpsc335.git

## 3. Self-check result
Paste a screenshot of `python check_project.py` (the summary lines).
<img width="694" height="243" alt="Screen Shot 2026-11-29 at 8 28 37 PM" src="https://github.com/user-attachments/assets/a87c7faf-433b-4a86-b3aa-87959085b24f" />


## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | | |
| 2 | merge_sort | | |
| 2 | lower_bound | | |
| 3 | MinHeap.push / pop | | |
| 4 | greedy_select | O(n log n) |As it goes through a merge_sort, it has O(n log n) time then goes linear after. |
| 5 | dp_select |O(n x C) |It would go through every possibility from the items to the capacity it has. |
| 6 | bfs_reachable |O(V + E) |It would visit every vertex while studying the edge we see. |
| 6 | dijkstra |O((V + E) log V) |As it processes the vertexes and the edges, it would be O(V log V) and O(E log V); putting it altogether would then be O((V + E) log V). |
| 6 | mst_kruskal |O(E log E) |As it sorts and iterates through all the edges, it becomes E log E since it has nothing to do with vertices. |
| 7 | kmp_search | | |
| 8 | tour_brute_force | | |
| 8 | tour_heuristic |O(n^k) |Even though it goes through shortcuts that would give a good answer, there is no guarantee that it would work. |

## 5. Doubling test (Speed report tab)
Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:
- What ratio do you see when n doubles?
- Does it match your Big-O? If not, why might that be?

## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

When there were 18 cooling slots and 15 candidates that are the top priority, the greedy did worse as it helped as it used 17 cooling slots but was unable to help the optimal amount of patients. As we would check between the greedy and the dynamic programming, the dynamic was able to help 80 patients while using the full cooling slot amount, while the greedy was only able to help 76 patients, missing 4 patients. While greedy can be helpful in other areas, it does not go well in this programming since it does not find the best mix between the cooling space and priority candidates.


## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
  
  Brute force can have about 8 stops or less for it to finish in under 5 seconds.
- In one example, how far was the heuristic from the exact answer?
  
  The answers were pretty close from the exact answer. Either they were similar or it was off by a minute when the routes were under 9 stops. When it became more than 9, it would be slower than the heuristics.
- In 2-3 sentences: why can't we use brute force for 50 stops?
  
  If we were to use brute force for 50 stops, it would be unmanageable. We would get 50 factorial and it would try to check every possible stop as it is trying to find the best outcome.

## 8. Limitations
Two limitations of your app or of the simulated data.

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.

Yarua: I built the greedy and the dynamic programming as well as the graphs and the heuristic tour. Once we got the code together, it became easy to test and to fix the bugs that was in the code since it all connects to each other. 
