from docx import Document

# Create a new Word document
doc = Document()
doc.add_heading('30-Day DSA Bootcamp Plan (Easy to Hard)', 0)

# Reorganized list: Easy → Medium → Hard (within each week)
plan_easy_to_hard = {
    "Week 1: Arrays, Strings, Hashing": [
        ("Two Sum", "https://leetcode.com/problems/two-sum/"),
        ("Valid Anagram", "https://leetcode.com/problems/valid-anagram/"),
        ("Happy Number", "https://leetcode.com/problems/happy-number/"),
        ("Maximum Subarray", "https://leetcode.com/problems/maximum-subarray/"),
        ("Best Time to Buy and Sell Stock", "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/"),
        ("Longest Substring Without Repeating Characters", "https://leetcode.com/problems/longest-substring-without-repeating-characters/"),
        ("Product of Array Except Self", "https://leetcode.com/problems/product-of-array-except-self/"),
        ("3Sum", "https://leetcode.com/problems/3sum/"),
        ("Container With Most Water", "https://leetcode.com/problems/container-with-most-water/"),
        ("Group Anagrams", "https://leetcode.com/problems/group-anagrams/"),
        ("Subarray Sum Equals K", "https://leetcode.com/problems/subarray-sum-equals-k/"),
        ("Subsets", "https://leetcode.com/problems/subsets/"),
        ("Subsets II", "https://leetcode.com/problems/subsets-ii/"),
        ("Permutations", "https://leetcode.com/problems/permutations/"),
        ("Combination Sum", "https://leetcode.com/problems/combination-sum/"),
        ("Word Search", "https://leetcode.com/problems/word-search/"),
        ("Combination Sum II", "https://leetcode.com/problems/combination-sum-ii/"),
        ("Minimum Window Substring", "https://leetcode.com/problems/minimum-window-substring/"),
        ("Longest Consecutive Sequence", "https://leetcode.com/problems/longest-consecutive-sequence/"),
        ("Sliding Window Maximum", "https://leetcode.com/problems/sliding-window-maximum/"),
        ("Trapping Rain Water", "https://leetcode.com/problems/trapping-rain-water/"),
        ("First Missing Positive", "https://leetcode.com/problems/first-missing-positive/"),
        ("Encode and Decode Strings", "https://leetcode.com/problems/encode-and-decode-strings/"),
        ("N-Queens", "https://leetcode.com/problems/n-queens/"),
        ("Sudoku Solver", "https://leetcode.com/problems/sudoku-solver/"),
    ],
    "Week 2: Linked Lists, Stacks, Queues, Trees": [
        ("Reverse Linked List", "https://leetcode.com/problems/reverse-linked-list/"),
        ("Merge Two Sorted Lists", "https://leetcode.com/problems/merge-two-sorted-lists/"),
        ("Linked List Cycle", "https://leetcode.com/problems/linked-list-cycle/"),
        ("Remove Nth Node From End", "https://leetcode.com/problems/remove-nth-node-from-end-of-list/"),
        ("Reorder List", "https://leetcode.com/problems/reorder-list/"),
        ("Valid Parentheses", "https://leetcode.com/problems/valid-parentheses/"),
        ("Min Stack", "https://leetcode.com/problems/min-stack/"),
        ("Implement Queue using Stacks", "https://leetcode.com/problems/implement-queue-using-stacks/"),
        ("Daily Temperatures", "https://leetcode.com/problems/daily-temperatures/"),
        ("Next Greater Element II", "https://leetcode.com/problems/next-greater-element-ii/"),
        ("Maximum Depth of Binary Tree", "https://leetcode.com/problems/maximum-depth-of-binary-tree/"),
        ("Invert Binary Tree", "https://leetcode.com/problems/invert-binary-tree/"),
        ("Binary Tree Level Order Traversal", "https://leetcode.com/problems/binary-tree-level-order-traversal/"),
        ("Validate BST", "https://leetcode.com/problems/validate-binary-search-tree/"),
        ("Lowest Common Ancestor of a BST", "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/"),
        ("Merge k Sorted Lists", "https://leetcode.com/problems/merge-k-sorted-lists/"),
        ("LRU Cache", "https://leetcode.com/problems/lru-cache/"),
        ("Basic Calculator", "https://leetcode.com/problems/basic-calculator/"),
        ("Binary Tree Maximum Path Sum", "https://leetcode.com/problems/binary-tree-maximum-path-sum/"),
        ("Serialize and Deserialize Binary Tree", "https://leetcode.com/problems/serialize-and-deserialize-binary-tree/"),
    ],
    "Week 3: Heaps, Graphs": [
        ("Kth Largest Element in an Array", "https://leetcode.com/problems/kth-largest-element-in-an-array/"),
        ("Top K Frequent Elements", "https://leetcode.com/problems/top-k-frequent-elements/"),
        ("Task Scheduler", "https://leetcode.com/problems/task-scheduler/"),
        ("Find Median from Data Stream", "https://leetcode.com/problems/find-median-from-data-stream/"),
        ("Number of Islands", "https://leetcode.com/problems/number-of-islands/"),
        ("Graph Valid Tree", "https://leetcode.com/problems/graph-valid-tree/"),
        ("Redundant Connection", "https://leetcode.com/problems/redundant-connection/"),
        ("Clone Graph", "https://leetcode.com/problems/clone-graph/"),
        ("Course Schedule", "https://leetcode.com/problems/course-schedule/"),
        ("Course Schedule II", "https://leetcode.com/problems/course-schedule-ii/"),
        ("Network Delay Time", "https://leetcode.com/problems/network-delay-time/"),
        ("Pacific Atlantic Water Flow", "https://leetcode.com/problems/pacific-atlantic-water-flow/"),
        ("Path With Minimum Effort", "https://leetcode.com/problems/path-with-minimum-effort/"),
        ("Word Ladder", "https://leetcode.com/problems/word-ladder/"),
        ("Swim in Rising Water", "https://leetcode.com/problems/swim-in-rising-water/"),
        ("Regions Cut By Slashes", "https://leetcode.com/problems/regions-cut-by-slashes/"),
    ],
    "Week 4: Dynamic Programming + Design": [
        ("Climbing Stairs", "https://leetcode.com/problems/climbing-stairs/"),
        ("House Robber", "https://leetcode.com/problems/house-robber/"),
        ("Unique Paths", "https://leetcode.com/problems/unique-paths/"),
        ("Decode Ways", "https://leetcode.com/problems/decode-ways/"),
        ("Coin Change", "https://leetcode.com/problems/coin-change/"),
        ("Longest Increasing Subsequence", "https://leetcode.com/problems/longest-increasing-subsequence/"),
        ("Palindrome Partitioning", "https://leetcode.com/problems/palindrome-partitioning/"),
        ("Palindrome Partitioning II", "https://leetcode.com/problems/palindrome-partitioning-ii/"),
        ("House Robber III", "https://leetcode.com/problems/house-robber-iii/"),
        ("Edit Distance", "https://leetcode.com/problems/edit-distance/"),
        ("Distinct Subsequences", "https://leetcode.com/problems/distinct-subsequences/"),
        ("Longest Increasing Path in a Matrix", "https://leetcode.com/problems/longest-increasing-path-in-a-matrix/"),
        ("Burst Balloons", "https://leetcode.com/problems/burst-balloons/"),
        ("Wildcard Matching", "https://leetcode.com/problems/wildcard-matching/"),
        ("Regular Expression Matching", "https://leetcode.com/problems/regular-expression-matching/"),
        ("LFU Cache", "https://leetcode.com/problems/lfu-cache/"),
        ("Design Twitter", "https://leetcode.com/problems/design-twitter/"),
    ]
}

# Add the plan into the document
for week, problems in plan_easy_to_hard.items():
    doc.add_heading(week, level=1)
    for title, link in problems:
        doc.add_paragraph(f"{title}: {link}")

# Save the document
file_path = "/mnt/data/DSA_30_Day_Bootcamp_Easy_to_Hard.docx"
doc.save(file_path)

file_path