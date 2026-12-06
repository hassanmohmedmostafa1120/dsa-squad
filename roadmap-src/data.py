# Problem data: one line per problem: slug|Title|Diff|pattern|why|flags
# flags: b = solve in both C++ and JS, t = Sunday timed mock, s = stretch (skippable if behind)
WEEKS = {}

WEEKS[1] = """fizz-buzz|Fizz Buzz|E|loop + conditions|Warm-up: read spec, handle every branch|b
concatenation-of-array|Concatenation of Array|E|array building|Learn vector/array APIs in both languages|b
build-array-from-permutation|Build Array from Permutation|E|index mapping|Indexing practice, O(n) time/space|
shuffle-the-array|Shuffle the Array|E|index arithmetic|Two-index thinking before two pointers|
richest-customer-wealth|Richest Customer Wealth|E|2D traversal|First nested loop, count O(m·n)|
kids-with-the-greatest-number-of-candies|Kids With the Greatest Number of Candies|E|precompute max|Why one pass beats n² comparisons|
max-consecutive-ones|Max Consecutive Ones|E|running counter|Seeds the sliding-window idea|
find-numbers-with-even-number-of-digits|Find Numbers with Even Number of Digits|E|digit math|Digit extraction with % and /|s
number-of-steps-to-reduce-a-number-to-zero|Number of Steps to Reduce a Number to Zero|E|simulation|Count steps, see O(log n)|s
palindrome-number|Palindrome Number|E|reverse digits|Overflow awareness in C++|
plus-one|Plus One|E|carry propagation|Edge case: all 9s|
defanging-an-ip-address|Defanging an IP Address|E|string building|String concatenation cost in C++ vs JS|s
final-value-of-variable-after-performing-operations|Final Value of Variable After Performing Operations|E|simulation|Fast string compare drill|s
length-of-last-word|Length of Last Word|E|scan from end|Reverse traversal, trailing spaces|
matrix-diagonal-sum|Matrix Diagonal Sum|E|2D indexing|Avoid double-counting the centre|
best-time-to-buy-and-sell-stock|Best Time to Buy and Sell Stock|E|track running min|Classic n² to n optimization|bt
third-maximum-number|Third Maximum Number|E|track top-3|Handle duplicates and INT_MIN|t
maximum-number-of-words-found-in-sentences|Maximum Number of Words Found in Sentences|E|counting|Quick string scan|s"""

WEEKS[2] = """two-sum|Two Sum|E|hash map complement|The canonical hash-map trade: space for time|b
contains-duplicate|Contains Duplicate|E|hash set|Set membership in O(1) average|
valid-anagram|Valid Anagram|E|frequency count|Count array vs map|b
jewels-and-stones|Jewels and Stones|E|hash set lookup|Fast membership|s
number-of-good-pairs|Number of Good Pairs|E|count pairs by frequency|n² brute force vs counting formula|
first-unique-character-in-a-string|First Unique Character in a String|E|two-pass counting|Count then scan|
ransom-note|Ransom Note|E|frequency count|Supply vs demand counting|
intersection-of-two-arrays|Intersection of Two Arrays|E|set intersection|Set operations in STL and JS|
intersection-of-two-arrays-ii|Intersection of Two Arrays II|E|multiset counting|Counts instead of presence|
majority-element|Majority Element|E|counting / Boyer-Moore|See O(1)-space trick after hash solution|
happy-number|Happy Number|E|cycle detection with set|Seen-set to detect loops|
isomorphic-strings|Isomorphic Strings|E|bidirectional map|Two maps keep a one-to-one mapping|
word-pattern|Word Pattern|E|bidirectional map|Same idea on words: transfer practice|s
single-number|Single Number|E|hash set (later XOR)|Hash now, revisit with XOR in month 7|
check-if-the-sentence-is-pangram|Check if the Sentence Is Pangram|E|presence array|26-slot array as a tiny hash|s
find-all-numbers-disappeared-in-an-array|Find All Numbers Disappeared in an Array|E|index marking|In-place marking instead of extra set|
group-anagrams|Group Anagrams|M|hash by canonical key|First Medium: choosing the key|bt
top-k-frequent-elements|Top K Frequent Elements|M|count + bucket sort|Combine map with buckets|t
longest-consecutive-sequence|Longest Consecutive Sequence|M|set + sequence starts|O(n) by only starting at sequence heads|t"""

WEEKS[3] = """running-sum-of-1d-array|Running Sum of 1d Array|E|prefix sum|Build the prefix array|b
find-the-highest-altitude|Find the Highest Altitude|E|prefix sum|Prefix as running state|s
find-pivot-index|Find Pivot Index|E|prefix vs suffix|Left sum, right sum = total - left - x|
sum-of-all-odd-length-subarrays|Sum of All Odd Length Subarrays|E|prefix sum ranges|Range sums in O(1)|
range-sum-query-immutable|Range Sum Query - Immutable|E|prefix sum class|First design-style class|b
left-and-right-sum-differences|Left and Right Sum Differences|E|prefix + suffix|Two directions of accumulation|s
pascals-triangle|Pascal's Triangle|E|row from previous row|Build-from-previous: a DP preview|
transpose-matrix|Transpose Matrix|E|2D index swap|Matrix shape change m×n to n×m|s
longest-common-prefix|Longest Common Prefix|E|vertical scan|Compare column by column|
product-of-array-except-self|Product of Array Except Self|M|prefix × suffix products|Prefix idea with multiplication|b
subarray-sum-equals-k|Subarray Sum Equals K|M|prefix sum + hash map|The key combo: count earlier prefixes|t
contiguous-array|Contiguous Array|M|prefix balance + first index|Map 0 to -1 then reuse prefix trick|
continuous-subarray-sum|Continuous Subarray Sum|M|prefix mod + hash|Remainders as keys|
subarray-sums-divisible-by-k|Subarray Sums Divisible by K|M|prefix mod counting|Negative mod pitfall in C++ and JS|t
range-sum-query-2d-immutable|Range Sum Query 2D - Immutable|M|2D prefix sum|Inclusion-exclusion|
valid-sudoku|Valid Sudoku|M|hash sets per row/col/box|Several hash sets at once|
spiral-matrix|Spiral Matrix|M|boundary simulation|Careful boundary bookkeeping|
rotate-image|Rotate Image|M|transpose + reverse|In-place matrix transform|
set-matrix-zeroes|Set Matrix Zeroes|M|marker row/col|O(1) space using first row/col|s"""

WEEKS[4] = """reverse-string|Reverse String|E|opposite pointers|The simplest two-pointer swap|b
valid-palindrome|Valid Palindrome|E|opposite pointers + skip|Skip non-alphanumerics|b
merge-strings-alternately|Merge Strings Alternately|E|parallel pointers|Two inputs, two indices|
move-zeroes|Move Zeroes|E|read/write pointers|In-place compaction|
remove-element|Remove Element|E|read/write pointers|Same template, different condition|
remove-duplicates-from-sorted-array|Remove Duplicates from Sorted Array|E|read/write pointers|Uses sortedness|
squares-of-a-sorted-array|Squares of a Sorted Array|E|opposite pointers fill from end|Largest square is at an end|
merge-sorted-array|Merge Sorted Array|E|merge from the back|Avoid overwriting by filling from end|
is-subsequence|Is Subsequence|E|parallel pointers|Greedy match|
reverse-words-in-a-string-iii|Reverse Words in a String III|E|segment reverse|Find word bounds then reverse|s
valid-palindrome-ii|Valid Palindrome II|E|pointers + one skip|Branch once on mismatch|
two-sum-ii-input-array-is-sorted|Two Sum II - Input Array Is Sorted|M|opposite pointers on sorted|Compare with hash version: O(1) space|t
3sum|3Sum|M|sort + fix one + two pointers|Dedup logic is the real lesson|bt
container-with-most-water|Container With Most Water|M|move the shorter side|Prove why the greedy move is safe|
remove-duplicates-from-sorted-array-ii|Remove Duplicates from Sorted Array II|M|read/write with lookback|Generalize keep-at-most-k|
sort-colors|Sort Colors|M|Dutch national flag|Three pointers|
reverse-words-in-a-string|Reverse Words in a String|M|trim + reverse|String handling edge cases|
3sum-closest|3Sum Closest|M|sort + two pointers|Same skeleton, new objective|s
trapping-rain-water|Trapping Rain Water|H|two pointers with max walls|First Hard: try, then study, revisit in month 3|ts"""

WEEKS[5] = """maximum-average-subarray-i|Maximum Average Subarray I|E|fixed window|Add right, drop left|b
contains-duplicate-ii|Contains Duplicate II|E|window + set|Window of size k as a set|
minimum-recolors-to-get-k-consecutive-black-blocks|Minimum Recolors to Get K Consecutive Black Blocks|E|fixed window count|Count inside the window|
find-the-k-beauty-of-a-number|Find the K-Beauty of a Number|E|fixed window on digits|Window on a string|s
substrings-of-size-three-with-distinct-characters|Substrings of Size Three with Distinct Characters|E|fixed window|Tiny window, check validity|s
maximum-number-of-vowels-in-a-substring-of-given-length|Maximum Number of Vowels in a Substring of Given Length|M|fixed window count|Fixed window on Medium|
number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold|Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold|M|fixed window sum|Avoid floating point|
longest-substring-without-repeating-characters|Longest Substring Without Repeating Characters|M|variable window + set|The variable-window template|bt
max-consecutive-ones-iii|Max Consecutive Ones III|M|variable window, at most k bad|Shrink while invalid|
longest-subarray-of-1s-after-deleting-one-element|Longest Subarray of 1's After Deleting One Element|M|variable window, at most 1 zero|Template transfer|
minimum-size-subarray-sum|Minimum Size Subarray Sum|M|shrinking window for minimum|Minimize instead of maximize|
fruit-into-baskets|Fruit Into Baskets|M|window with at most 2 kinds|Map count inside window|
longest-repeating-character-replacement|Longest Repeating Character Replacement|M|window + max frequency|Validity = len - maxFreq <= k|t
permutation-in-string|Permutation in String|M|fixed window + counts|Compare count arrays|
find-all-anagrams-in-a-string|Find All Anagrams in a String|M|fixed window + counts|Collect every match|
subarray-product-less-than-k|Subarray Product Less Than K|M|window counting subarrays|Count = right - left + 1|
maximum-points-you-can-obtain-from-cards|Maximum Points You Can Obtain from Cards|M|complement window|Flip the question|
binary-subarrays-with-sum|Binary Subarrays With Sum|M|atMost(k) - atMost(k-1)|The exact-k trick|s
minimum-window-substring|Minimum Window Substring|H|window + need/have counts|The window boss problem|t"""

WEEKS[6] = """sort-an-array|Sort an Array|M|merge sort / quick sort|Implement sorting yourself once|b
relative-sort-array|Relative Sort Array|E|counting sort|Sort without comparisons|
sort-array-by-parity|Sort Array By Parity|E|partition|Partition step of quicksort|s
height-checker|Height Checker|E|sort and compare|Sorting as a tool|s
largest-perimeter-triangle|Largest Perimeter Triangle|E|sort + greedy check|Sorting unlocks a greedy rule|
how-many-numbers-are-smaller-than-the-current-number|How Many Numbers Are Smaller Than the Current Number|E|sort + index / counting|Three solutions, compare Big O|
sort-the-people|Sort the People|E|sort with custom key|Comparators in C++ and JS|b
largest-number|Largest Number|M|custom comparator|Comparator correctness (a+b vs b+a)|t
binary-search|Binary Search|E|classic binary search|Lock in one invariant: lo <= hi|b
search-insert-position|Search Insert Position|E|lower bound|Return lo on exit|
sqrtx|Sqrt(x)|E|search on answer|Overflow: use long long or mid <= x/mid|
first-bad-version|First Bad Version|E|first true|Boundary search template|
guess-number-higher-or-lower|Guess Number Higher or Lower|E|classic|API-driven search|s
valid-perfect-square|Valid Perfect Square|E|search on answer|Repeat the template cold|s
arranging-coins|Arranging Coins|E|search on answer|Monotonic predicate|
find-smallest-letter-greater-than-target|Find Smallest Letter Greater Than Target|E|upper bound|Wrap-around edge case|
count-negative-numbers-in-a-sorted-matrix|Count Negative Numbers in a Sorted Matrix|E|staircase / binary search|O(m+n) staircase walk|
find-first-and-last-position-of-element-in-sorted-array|Find First and Last Position of Element in Sorted Array|M|lower + upper bound|Two boundary searches|t
search-a-2d-matrix|Search a 2D Matrix|M|flatten index|Treat matrix as 1D array|"""

WEEKS[7] = """fibonacci-number|Fibonacci Number|E|recursion + memo|Recursion tree, why it is O(2^n)|b
power-of-two|Power of Two|E|recursion / bits|Base case thinking|
power-of-three|Power of Three|E|recursion|Same shape, new base|s
powx-n|Pow(x, n)|M|fast exponentiation|Divide and conquer halves the work|t
k-th-symbol-in-grammar|K-th Symbol in Grammar|M|recursion on structure|Reason about the parent|
find-the-winner-of-the-circular-game|Find the Winner of the Circular Game|M|recursion / queue|Josephus recurrence|
count-good-numbers|Count Good Numbers|M|fast power mod|Modular arithmetic pitfalls|s
find-minimum-in-rotated-sorted-array|Find Minimum in Rotated Sorted Array|M|binary search on rotation|Compare mid with right|t
search-in-rotated-sorted-array|Search in Rotated Sorted Array|M|which half is sorted|Classic interview question|b
find-peak-element|Find Peak Element|M|binary search on slope|Not every binary search needs sorted data|
single-element-in-a-sorted-array|Single Element in a Sorted Array|M|binary search on parity|Index pairing invariant|
koko-eating-bananas|Koko Eating Bananas|M|binary search on answer|The most reusable pattern this month|t
capacity-to-ship-packages-within-d-days|Capacity To Ship Packages Within D Days|M|binary search on answer|Same pattern, new story|
minimum-number-of-days-to-make-m-bouquets|Minimum Number of Days to Make m Bouquets|M|binary search on answer|Feasibility check function|
find-the-smallest-divisor-given-a-threshold|Find the Smallest Divisor Given a Threshold|M|binary search on answer|Fast transfer drill|s
time-based-key-value-store|Time Based Key-Value Store|M|map + binary search|Design + upper_bound|
search-in-rotated-sorted-array-ii|Search in Rotated Sorted Array II|M|rotation with duplicates|Worst case degrades to O(n)|s
median-of-two-sorted-arrays|Median of Two Sorted Arrays|H|partition binary search|Hard: attempt, study, re-solve later|s"""

WEEKS[8] = """middle-of-the-linked-list|Middle of the Linked List|E|fast & slow pointers|Pointer basics on nodes|b
reverse-linked-list|Reverse Linked List|E|iterative + recursive reversal|Must be automatic, both ways|b
merge-two-sorted-lists|Merge Two Sorted Lists|E|dummy head merge|Dummy node pattern|b
linked-list-cycle|Linked List Cycle|E|Floyd's cycle detection|Fast/slow meet|
remove-linked-list-elements|Remove Linked List Elements|E|dummy head deletion|Delete safely|
remove-duplicates-from-sorted-list|Remove Duplicates from Sorted List|E|skip duplicates|Pointer rewiring|s
convert-binary-number-in-a-linked-list-to-integer|Convert Binary Number in a Linked List to Integer|E|traversal + shift|Traverse and accumulate|s
palindrome-linked-list|Palindrome Linked List|E|middle + reverse half|Combine two templates|t
intersection-of-two-linked-lists|Intersection of Two Linked Lists|E|switch heads trick|Length alignment insight|
design-linked-list|Design Linked List|M|implement the structure|Build it in C++ and JS|b
remove-nth-node-from-end-of-list|Remove Nth Node From End of List|M|gap pointers|n-step lead|
add-two-numbers|Add Two Numbers|M|carry while traversing|Digits as list nodes|t
linked-list-cycle-ii|Linked List Cycle II|M|Floyd + entry point|Understand the math|
odd-even-linked-list|Odd Even Linked List|M|two chains|Split and rejoin|
swap-nodes-in-pairs|Swap Nodes in Pairs|M|pairwise rewiring|Recursion on lists|
rotate-list|Rotate List|M|length + reconnect|Make a ring then cut|
reorder-list|Reorder List|M|middle + reverse + merge|Three templates in one|t
reverse-linked-list-ii|Reverse Linked List II|M|partial reversal|Precise pointer bookkeeping|
copy-list-with-random-pointer|Copy List with Random Pointer|M|hash map old to new|Map nodes to clones|s"""

WEEKS[9] = """valid-parentheses|Valid Parentheses|E|stack matching|The stack hello-world|b
baseball-game|Baseball Game|E|stack simulation|Push/pop by rules|
backspace-string-compare|Backspace String Compare|E|stack or reverse pointers|Two solutions: O(n) and O(1) space|
remove-all-adjacent-duplicates-in-string|Remove All Adjacent Duplicates In String|E|stack as string|Use the string itself as a stack|
make-the-string-great|Make The String Great|E|stack cancel|Same pattern, new rule|s
implement-queue-using-stacks|Implement Queue using Stacks|E|two stacks|Amortized O(1)|b
implement-stack-using-queues|Implement Stack using Queues|E|queue rotation|Know your container APIs|s
number-of-recent-calls|Number of Recent Calls|E|queue window|Queue as a time window|
min-stack|Min Stack|M|stack of pairs|Auxiliary state per element|b
evaluate-reverse-polish-notation|Evaluate Reverse Polish Notation|M|operand stack|Expression evaluation|t
removing-stars-from-a-string|Removing Stars From a String|M|stack|Fast drill|s
simplify-path|Simplify Path|M|stack of directories|Split + stack|
decode-string|Decode String|M|two stacks / recursion|Nested structure|t
asteroid-collision|Asteroid Collision|M|stack with collisions|Loop inside the push|
design-circular-queue|Design Circular Queue|M|ring buffer|Modulo indexing|
lru-cache|LRU Cache|M|hash map + doubly linked list|Classic design question|bt"""

WEEKS[10] = """next-greater-element-i|Next Greater Element I|E|monotonic decreasing stack|The template on an Easy|b
final-prices-with-a-special-discount-in-a-shop|Final Prices With a Special Discount in a Shop|E|next smaller element|Mirror template|
daily-temperatures|Daily Temperatures|M|next greater with distance|Store indices, not values|bt
next-greater-element-ii|Next Greater Element II|M|circular monotonic stack|Loop 2n with modulo|
online-stock-span|Online Stock Span|M|previous greater, streaming|Stack of (price, span)|
car-fleet|Car Fleet|M|sort + stack of times|Model the problem first|t
remove-k-digits|Remove K Digits|M|greedy monotonic increasing|Greedy + stack combo|
remove-duplicate-letters|Remove Duplicate Letters|M|monotonic stack + last index|Add a constraint to the template|s
132-pattern|132 Pattern|M|monotonic stack from right|Track the best "2"|
sum-of-subarray-minimums|Sum of Subarray Minimums|M|contribution technique|Previous/next smaller bounds|t
maximum-width-ramp|Maximum Width Ramp|M|decreasing stack + reverse scan|Build then sweep|s
score-of-parentheses|Score of Parentheses|M|stack of scores|Depth reasoning|s
minimum-add-to-make-parentheses-valid|Minimum Add to Make Parentheses Valid|M|balance counter|Stack replaced by a counter|
largest-rectangle-in-histogram|Largest Rectangle in Histogram|H|increasing stack widths|The Hard every monotonic stack leads to|t
maximal-rectangle|Maximal Rectangle|H|histogram per row|Reduce 2D to the previous problem|s
longest-valid-parentheses|Longest Valid Parentheses|H|stack of indices|Base index trick|s"""

WEEKS[11] = """binary-tree-inorder-traversal|Binary Tree Inorder Traversal|E|DFS recursive + iterative|Write the iterative stack version too|b
binary-tree-preorder-traversal|Binary Tree Preorder Traversal|E|DFS|Order of visit|
binary-tree-postorder-traversal|Binary Tree Postorder Traversal|E|DFS|Children before parent|
maximum-depth-of-binary-tree|Maximum Depth of Binary Tree|E|bottom-up DFS|Return values up the tree|b
minimum-depth-of-binary-tree|Minimum Depth of Binary Tree|E|BFS early exit|When BFS beats DFS|
invert-binary-tree|Invert Binary Tree|E|recursive swap|Trust the recursion|
same-tree|Same Tree|E|parallel DFS|Two trees at once|
symmetric-tree|Symmetric Tree|E|mirror DFS|Mirror pairing|
path-sum|Path Sum|E|top-down DFS|Pass state down|
binary-tree-paths|Binary Tree Paths|E|DFS with path|Path building and undo|s
sum-of-left-leaves|Sum of Left Leaves|E|DFS with flag|Context from parent|s
average-of-levels-in-binary-tree|Average of Levels in Binary Tree|E|BFS by level|Level-size loop|
maximum-depth-of-n-ary-tree|Maximum Depth of N-ary Tree|E|DFS on children list|Generalize beyond binary|s
binary-tree-level-order-traversal|Binary Tree Level Order Traversal|M|BFS by level|The BFS template|bt
binary-tree-right-side-view|Binary Tree Right Side View|M|BFS last of level|Template reuse|t
binary-tree-zigzag-level-order-traversal|Binary Tree Zigzag Level Order Traversal|M|BFS + direction flag|Small twist on BFS|"""

WEEKS[12] = """diameter-of-binary-tree|Diameter of Binary Tree|E|height + global best|Return one thing, record another|b
balanced-binary-tree|Balanced Binary Tree|E|height with early fail|O(n) instead of O(n²)|
subtree-of-another-tree|Subtree of Another Tree|E|DFS + same tree|Compose functions|
merge-two-binary-trees|Merge Two Binary Trees|E|parallel DFS build|Build new tree recursively|s
count-good-nodes-in-binary-tree|Count Good Nodes in Binary Tree|M|top-down max|State passed down|
path-sum-ii|Path Sum II|M|DFS + backtrack path|Prepares backtracking|
path-sum-iii|Path Sum III|M|prefix sum on tree paths|Month 1 prefix trick on trees|t
lowest-common-ancestor-of-a-binary-tree|Lowest Common Ancestor of a Binary Tree|M|post-order search|Classic recursion reasoning|t
construct-binary-tree-from-preorder-and-inorder-traversal|Construct Binary Tree from Preorder and Inorder Traversal|M|divide by root index|Hash map for O(n)|
flatten-binary-tree-to-linked-list|Flatten Binary Tree to Linked List|M|reverse preorder|In-place rewiring|
sum-root-to-leaf-numbers|Sum Root to Leaf Numbers|M|top-down accumulate|Number building|s
maximum-width-of-binary-tree|Maximum Width of Binary Tree|M|BFS with indices|Overflow-safe indexing|
all-nodes-distance-k-in-binary-tree|All Nodes Distance K in Binary Tree|M|tree to graph + BFS|Bridge to graphs|
populating-next-right-pointers-in-each-node|Populating Next Right Pointers in Each Node|M|level linking|O(1) space level walk|s
binary-tree-maximum-path-sum|Binary Tree Maximum Path Sum|H|height-style DFS with negatives|Diameter idea, harder|t
serialize-and-deserialize-binary-tree|Serialize and Deserialize Binary Tree|H|preorder with nulls|Design + recursion|bs"""

WEEKS[13] = """search-in-a-binary-search-tree|Search in a Binary Search Tree|E|BST walk|Use ordering to prune|b
range-sum-of-bst|Range Sum of BST|E|pruned DFS|Skip subtrees by value|
minimum-absolute-difference-in-bst|Minimum Absolute Difference in BST|E|inorder is sorted|Key BST property|
two-sum-iv-input-is-a-bst|Two Sum IV - Input is a BST|E|DFS + set|Month 1 pattern on a tree|s
convert-sorted-array-to-binary-search-tree|Convert Sorted Array to Binary Search Tree|E|divide at middle|Balanced build|
find-mode-in-binary-search-tree|Find Mode in Binary Search Tree|E|inorder run-length|Sorted stream counting|s
increasing-order-search-tree|Increasing Order Search Tree|E|inorder relink|Rewire in order|s
insert-into-a-binary-search-tree|Insert into a Binary Search Tree|M|BST walk + attach|Core operation|b
delete-node-in-a-bst|Delete Node in a BST|M|successor replacement|The hardest basic operation|bt
lowest-common-ancestor-of-a-binary-search-tree|Lowest Common Ancestor of a Binary Search Tree|M|split point|Compare with week 12 version|
validate-binary-search-tree|Validate Binary Search Tree|M|bounds passed down|Common wrong answer: only check children|t
kth-smallest-element-in-a-bst|Kth Smallest Element in a BST|M|iterative inorder|Stop early|
binary-search-tree-iterator|Binary Search Tree Iterator|M|controlled inorder stack|Lazy traversal|
trim-a-binary-search-tree|Trim a Binary Search Tree|M|recursive pruning|Return new subtree root|
convert-bst-to-greater-tree|Convert BST to Greater Tree|M|reverse inorder|Running sum in reverse order|
recover-binary-search-tree|Recover Binary Search Tree|M|find two inversions|Inorder anomaly detection|ts"""

WEEKS[14] = """last-stone-weight|Last Stone Weight|E|max-heap simulation|First priority_queue|b
kth-largest-element-in-a-stream|Kth Largest Element in a Stream|E|min-heap of size k|Top-k template|b
relative-ranks|Relative Ranks|E|heap or sort|Ranking|s
the-k-weakest-rows-in-a-matrix|The K Weakest Rows in a Matrix|E|heap of pairs|Pair ordering|
kth-largest-element-in-an-array|Kth Largest Element in an Array|M|heap of size k / quickselect|Two approaches, compare|bt
k-closest-points-to-origin|K Closest Points to Origin|M|max-heap of size k|Custom comparator|
sort-characters-by-frequency|Sort Characters By Frequency|M|count + heap|Map then heap|
top-k-frequent-words|Top K Frequent Words|M|heap with tie-break|Comparator with two keys|
task-scheduler|Task Scheduler|M|greedy + heap / math|Simulate, then find the formula|t
reorganize-string|Reorganize String|M|greedy most-frequent first|Heap-driven greedy|
find-k-pairs-with-smallest-sums|Find K Pairs with Smallest Sums|M|heap frontier expansion|Lazy expansion|
kth-smallest-element-in-a-sorted-matrix|Kth Smallest Element in a Sorted Matrix|M|heap merge / binary search on value|Two patterns meet|s
seat-reservation-manager|Seat Reservation Manager|M|min-heap design|Heap in a class|
total-cost-to-hire-k-workers|Total Cost to Hire K Workers|M|two heaps from both ends|Careful bookkeeping|s
single-threaded-cpu|Single-Threaded CPU|M|sort + heap simulation|Event simulation|t
merge-k-sorted-lists|Merge k Sorted Lists|H|heap of list heads|Lists + heaps|t
find-median-from-data-stream|Find Median from Data Stream|H|two heaps|Balance two halves|b
ipo|IPO|H|sort + max-heap greedy|Unlock-then-pick pattern|s"""

WEEKS[15] = """binary-watch|Binary Watch|E|enumerate combinations|Warm-up enumeration|s
subsets|Subsets|M|include / exclude|The backtracking skeleton|bt
subsets-ii|Subsets II|M|skip duplicates at same depth|Dedup rule|
permutations|Permutations|M|used[] array|Order matters|b
permutations-ii|Permutations II|M|sort + skip duplicates|Dedup for permutations|
combinations|Combinations|M|start index + pruning|Prune by remaining count|
combination-sum|Combination Sum|M|reuse allowed|Same index recursion|t
combination-sum-ii|Combination Sum II|M|no reuse + dedup|Combine both rules|
combination-sum-iii|Combination Sum III|M|bounded choice|Small search space|s
letter-combinations-of-a-phone-number|Letter Combinations of a Phone Number|M|product of choices|Branching factor intuition|
generate-parentheses|Generate Parentheses|M|constrained generation|Prune invalid states early|t
letter-case-permutation|Letter Case Permutation|M|branch on letters|Binary choice per char|s
palindrome-partitioning|Palindrome Partitioning|M|cut positions|Partition backtracking|
restore-ip-addresses|Restore IP Addresses|M|segment backtracking|Validation inside search|
word-search|Word Search|M|grid DFS + visited|Grid backtracking, bridge to graphs|t
matchsticks-to-square|Matchsticks to Square|M|bucket filling + pruning|Sort descending to prune|s
n-queens|N-Queens|H|columns + diagonals sets|The classic Hard backtracking|
sudoku-solver|Sudoku Solver|H|constraint backtracking|Big search with pruning|s"""

WEEKS[16] = """assign-cookies|Assign Cookies|E|sort + greedy match|Greedy with proof sketch|b
lemonade-change|Lemonade Change|E|greedy simulation|Choose the safest change|
maximum-units-on-a-truck|Maximum Units on a Truck|E|sort by value|Fractional-knapsack style|
can-place-flowers|Can Place Flowers|E|greedy left to right|Local choice is safe|
split-a-string-in-balanced-strings|Split a String in Balanced Strings|E|greedy counter|Cut as early as possible|s
jump-game|Jump Game|M|track farthest reach|Greedy beats DP here|bt
jump-game-ii|Jump Game II|M|BFS-like levels|Implicit BFS|t
gas-station|Gas Station|M|reset start on deficit|Exchange argument|
hand-of-straights|Hand of Straights|M|ordered map greedy|std::map vs JS sort|
partition-labels|Partition Labels|M|last occurrence|Extend the window greedily|
boats-to-save-people|Boats to Save People|M|sort + two pointers|Greedy pairing|
two-city-scheduling|Two City Scheduling|M|sort by difference|Find the right sort key|
valid-parenthesis-string|Valid Parenthesis String|M|range of open counts|Greedy with a range|t
bag-of-tokens|Bag of Tokens|M|sort + two pointers|Greedy trade-off|s
minimum-deletions-to-make-character-frequencies-unique|Minimum Deletions to Make Character Frequencies Unique|M|count + greedy decrement|Frequency greedy|s
increasing-triplet-subsequence|Increasing Triplet Subsequence|M|two smallest so far|LIS preview|
candy|Candy|H|two passes|Two-direction constraint|ts"""

WEEKS[17] = """summary-ranges|Summary Ranges|E|group consecutive|Interval output formatting|b
maximum-population-year|Maximum Population Year|E|difference array|Sweep preview|
determine-if-two-events-have-conflict|Determine if Two Events Have Conflict|E|overlap test|max(start) <= min(end)|s
merge-intervals|Merge Intervals|M|sort by start + merge|The interval template|bt
insert-interval|Insert Interval|M|three phases|Before, overlap, after|t
non-overlapping-intervals|Non-overlapping Intervals|M|sort by end greedy|Activity selection|
minimum-number-of-arrows-to-burst-balloons|Minimum Number of Arrows to Burst Balloons|M|sort by end greedy|Same proof, new story|
interval-list-intersections|Interval List Intersections|M|two pointers on intervals|Advance the one ending first|
remove-covered-intervals|Remove Covered Intervals|M|sort start asc, end desc|Sort-key trick|s
my-calendar-i|My Calendar I|M|ordered set lookup|std::map lower_bound|
car-pooling|Car Pooling|M|difference array / sweep|Events at timestamps|t
corporate-flight-bookings|Corporate Flight Bookings|M|difference array|Range update in O(1)|
count-days-without-meetings|Count Days Without Meetings|M|merge then count gaps|Template reuse|s
maximum-number-of-events-that-can-be-attended|Maximum Number of Events That Can Be Attended|M|sort + min-heap by end|Heaps meet intervals|
video-stitching|Video Stitching|M|greedy cover|Interval covering|s
data-stream-as-disjoint-intervals|Data Stream as Disjoint Intervals|H|ordered map merge|Design with intervals|s
minimum-interval-to-include-each-query|Minimum Interval to Include Each Query|H|offline sort + heap|Offline query processing|t"""

WEEKS[18] = """flood-fill|Flood Fill|E|grid DFS|The grid traversal template|b
island-perimeter|Island Perimeter|E|grid counting|Neighbour checks|
number-of-islands|Number of Islands|M|count components|Most-asked grid problem|bt
max-area-of-island|Max Area of Island|M|DFS returns size|Return values from DFS|
surrounded-regions|Surrounded Regions|M|DFS from border|Reverse thinking|
pacific-atlantic-water-flow|Pacific Atlantic Water Flow|M|multi-source from oceans|Search from targets|t
rotting-oranges|Rotting Oranges|M|multi-source BFS|BFS levels = minutes|bt
01-matrix|01 Matrix|M|multi-source BFS from zeros|Distances to nearest|
shortest-path-in-binary-matrix|Shortest Path in Binary Matrix|M|BFS shortest path|8 directions|
number-of-closed-islands|Number of Closed Islands|M|border elimination + count|Combine two ideas|
number-of-enclaves|Number of Enclaves|M|border DFS|Fast transfer|s
count-sub-islands|Count Sub Islands|M|DFS with condition|Two grids at once|s
as-far-from-land-as-possible|As Far from Land as Possible|M|multi-source BFS|Max of min distances|s
nearest-exit-from-entrance-in-maze|Nearest Exit from Entrance in Maze|M|BFS|Exit conditions|
find-all-groups-of-farmland|Find All Groups of Farmland|M|grid scan|Rectangles shortcut|s
shortest-bridge|Shortest Bridge|M|DFS mark + BFS expand|DFS and BFS together|t
snakes-and-ladders|Snakes and Ladders|M|BFS on board states|Index mapping is the trap|
making-a-large-island|Making A Large Island|H|label components + sizes|Precompute then combine|s"""

WEEKS[19] = """find-if-path-exists-in-graph|Find if Path Exists in Graph|E|adjacency list + BFS/DFS|Build a graph from edges|b
find-center-of-star-graph|Find Center of Star Graph|E|degree reasoning|Observation over code|s
find-the-town-judge|Find the Town Judge|E|in/out degree|Degree counting|
keys-and-rooms|Keys and Rooms|M|DFS reachability|Visited set on a graph|
number-of-provinces|Number of Provinces|M|components on adjacency matrix|DFS on matrix input|b
clone-graph|Clone Graph|M|DFS + hash map clone|Like copy-random-list|t
is-graph-bipartite|Is Graph Bipartite?|M|2-coloring BFS|Colors as state|
possible-bipartition|Possible Bipartition|M|2-coloring|Transfer practice|s
all-paths-from-source-to-target|All Paths From Source to Target|M|DFS on DAG + backtrack|Backtracking on graphs|
reorder-routes-to-make-all-paths-lead-to-the-city-zero|Reorder Routes to Make All Paths Lead to the City Zero|M|DFS with edge direction|Store direction in edges|
count-unreachable-pairs-of-nodes-in-an-undirected-graph|Count Unreachable Pairs of Nodes in an Undirected Graph|M|component sizes|Combinatorics on components|s
evaluate-division|Evaluate Division|M|weighted graph DFS|Model ratios as edges|t
minimum-genetic-mutation|Minimum Genetic Mutation|M|BFS on states|Implicit graph|
open-the-lock|Open the Lock|M|BFS on states|Generate neighbours|
detonate-the-maximum-bombs|Detonate the Maximum Bombs|M|directed reachability|Edges from geometry|
find-eventual-safe-states|Find Eventual Safe States|M|DFS 3-color cycle detection|Cycle detection in directed graphs|t
word-ladder|Word Ladder|H|BFS on word states|Classic Hard BFS|"""

WEEKS[20] = """course-schedule|Course Schedule|M|cycle detection / Kahn|Topological sort basics|bt
course-schedule-ii|Course Schedule II|M|Kahn's algorithm order|Output the order|b
find-all-possible-recipes-from-given-supplies|Find All Possible Recipes from Given Supplies|M|topo sort on strings|Map strings to nodes|
course-schedule-iv|Course Schedule IV|M|topo + reachability sets|Propagate along order|s
minimum-height-trees|Minimum Height Trees|M|peel leaves (topo on tree)|Topo idea on undirected trees|t
loud-and-rich|Loud and Rich|M|topo / memo DFS|Propagate best answer|s
find-closest-node-to-given-two-nodes|Find Closest Node to Given Two Nodes|M|functional graph distances|One outgoing edge per node|
redundant-connection|Redundant Connection|M|union-find|DSU with path compression|bt
number-of-operations-to-make-network-connected|Number of Operations to Make Network Connected|M|DSU component count|Count spare edges|
satisfiability-of-equality-equations|Satisfiability of Equality Equations|M|DSU two passes|Union then check|
accounts-merge|Accounts Merge|M|DSU on emails|DSU with string keys|t
smallest-string-with-swaps|Smallest String With Swaps|M|DSU + sort per group|Groups then sort|
most-stones-removed-with-same-row-or-column|Most Stones Removed with Same Row or Column|M|DSU on rows/cols|Answer = n - components|
lexicographically-smallest-equivalent-string|Lexicographically Smallest Equivalent String|M|DSU with min root|Choose root wisely|s
regions-cut-by-slashes|Regions Cut By Slashes|M|DSU on triangles|Model the grid|s
largest-color-value-in-a-directed-graph|Largest Color Value in a Directed Graph|H|topo + DP counts|Topo order DP preview|t
longest-cycle-in-a-graph|Longest Cycle in a Graph|H|functional graph cycles|Timestamps per visit|s
redundant-connection-ii|Redundant Connection II|H|DSU + in-degree cases|Case analysis|s"""

WEEKS[21] = """network-delay-time|Network Delay Time|M|Dijkstra|Min-heap shortest path|bt
path-with-minimum-effort|Path With Minimum Effort|M|Dijkstra on grid (max edge)|Change the relax rule|
path-with-maximum-probability|Path with Maximum Probability|M|Dijkstra with max-heap|Product instead of sum|
cheapest-flights-within-k-stops|Cheapest Flights Within K Stops|M|Bellman-Ford limited rounds|When Dijkstra breaks|t
find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance|Find the City With the Smallest Number of Neighbors at a Threshold Distance|M|Floyd-Warshall|All-pairs shortest paths|
number-of-ways-to-arrive-at-destination|Number of Ways to Arrive at Destination|M|Dijkstra + path counting|Count while relaxing|
min-cost-to-connect-all-points|Min Cost to Connect All Points|M|Prim / Kruskal MST|Minimum spanning tree|bt
minimum-score-of-a-path-between-two-cities|Minimum Score of a Path Between Two Cities|M|component min edge|Read carefully: not a shortest path|s
shortest-path-with-alternating-colors|Shortest Path with Alternating Colors|M|BFS with state|State = (node, last colour)|
jump-game-iii|Jump Game III|M|BFS/DFS on indices|Array as graph|s
swim-in-rising-water|Swim in Rising Water|H|Dijkstra / binary search + BFS|Two valid approaches|t
minimum-obstacle-removal-to-reach-corner|Minimum Obstacle Removal to Reach Corner|H|0-1 BFS|Deque shortest path|
minimum-cost-to-make-at-least-one-valid-path-in-a-grid|Minimum Cost to Make at Least One Valid Path in a Grid|H|0-1 BFS|Transfer 0-1 BFS|s
jump-game-iv|Jump Game IV|H|BFS + value groups|Clear the group to stay O(n)|
bus-routes|Bus Routes|H|BFS over routes|Choose the right node type|
reconstruct-itinerary|Reconstruct Itinerary|H|Hierholzer Eulerian path|Post-order DFS insight|s
second-minimum-time-to-reach-destination|Second Minimum Time to Reach Destination|H|BFS keep two distances|Generalize visited|s"""

WEEKS[22] = """climbing-stairs|Climbing Stairs|E|1D DP recurrence|Recursion to memo to table|b
n-th-tribonacci-number|N-th Tribonacci Number|E|rolling variables|O(1) space DP|s
min-cost-climbing-stairs|Min Cost Climbing Stairs|E|min over choices|State and transition|
house-robber|House Robber|M|take / skip|The take-or-skip DP|bt
house-robber-ii|House Robber II|M|circular split into two runs|Reduce to solved problem|
maximum-subarray|Maximum Subarray|M|Kadane|DP with reset|b
maximum-product-subarray|Maximum Product Subarray|M|track max and min|Negatives flip sign|t
best-time-to-buy-and-sell-stock-ii|Best Time to Buy and Sell Stock II|M|state DP / greedy|Hold vs not-hold states|
decode-ways|Decode Ways|M|string DP|Careful with zeros|t
delete-and-earn|Delete and Earn|M|reduce to house robber|Transform the input|
solving-questions-with-brainpower|Solving Questions With Brainpower|M|DP from the right|Backward DP|s
coin-change|Coin Change|M|unbounded min DP|Classic DP every interview uses|bt
perfect-squares|Perfect Squares|M|unbounded min DP|Same shape as coin change|s
word-break|Word Break|M|prefix DP + set|Strings meet DP|t"""

WEEKS[23] = """longest-increasing-subsequence|Longest Increasing Subsequence|M|O(n²) DP then patience sort|Two complexities, learn both|bt
number-of-longest-increasing-subsequence|Number of Longest Increasing Subsequence|M|LIS + count|Two arrays together|s
largest-divisible-subset|Largest Divisible Subset|M|LIS variant + reconstruct|Rebuild the answer|
russian-doll-envelopes|Russian Doll Envelopes|H|sort + LIS binary search|Sort-key trick + LIS|t
longest-arithmetic-subsequence-of-given-difference|Longest Arithmetic Subsequence of Given Difference|M|hash map DP|DP keyed by value|
partition-equal-subset-sum|Partition Equal Subset Sum|M|0/1 knapsack boolean|The knapsack template|bt
target-sum|Target Sum|M|knapsack counting|Transform to subset sum|t
last-stone-weight-ii|Last Stone Weight II|M|knapsack in disguise|Spot the model|s
ones-and-zeroes|Ones and Zeroes|M|2D-capacity knapsack|Two weights|
coin-change-ii|Coin Change II|M|unbounded counting|Loop order matters|
combination-sum-iv|Combination Sum IV|M|ordered counting|Compare loop order with coin change II|
count-ways-to-build-good-strings|Count Ways To Build Good Strings|M|1D counting DP|Climbing stairs in disguise|s
minimum-cost-for-tickets|Minimum Cost For Tickets|M|day-based DP|Lookback windows|
best-time-to-buy-and-sell-stock-with-cooldown|Best Time to Buy and Sell Stock with Cooldown|M|state machine DP|Three states|t"""

WEEKS[24] = """unique-paths|Unique Paths|M|grid DP|2D table basics|b
unique-paths-ii|Unique Paths II|M|grid DP with obstacles|Base cases matter|
minimum-path-sum|Minimum Path Sum|M|grid min DP|In-place DP option|
pascals-triangle-ii|Pascal's Triangle II|E|1D rolling row|Space optimization|s
triangle|Triangle|M|bottom-up DP|Direction choice simplifies|t
minimum-falling-path-sum|Minimum Falling Path Sum|M|row-to-row DP|Three parents|
unique-binary-search-trees|Unique Binary Search Trees|M|Catalan DP|Split by root|
maximal-square|Maximal Square|M|min of three neighbours|Clever recurrence|bt
count-square-submatrices-with-all-ones|Count Square Submatrices with All Ones|M|same recurrence, sum it|Transfer|s
out-of-boundary-paths|Out of Boundary Paths|M|3D DP (moves, r, c)|Add a dimension|
knight-probability-in-chessboard|Knight Probability in Chessboard|M|probability DP|DP over steps|s
longest-increasing-path-in-a-matrix|Longest Increasing Path in a Matrix|H|DFS + memo|Memoized graph search|t
dungeon-game|Dungeon Game|H|reverse grid DP|Solve from the end|
cherry-pickup-ii|Cherry Pickup II|H|two walkers DP|State compression of two robots|s"""

WEEKS[25] = """longest-common-subsequence|Longest Common Subsequence|M|two-string DP|The two-sequence template|bt
delete-operation-for-two-strings|Delete Operation for Two Strings|M|LCS reuse|Answer from LCS|
minimum-ascii-delete-sum-for-two-strings|Minimum ASCII Delete Sum for Two Strings|M|weighted LCS|Change the cost|s
uncrossed-lines|Uncrossed Lines|M|LCS in disguise|Spot the model|s
edit-distance|Edit Distance|M|three operations DP|Must-know classic|bt
longest-palindromic-substring|Longest Palindromic Substring|M|expand around center|Center expansion vs DP|t
palindromic-substrings|Palindromic Substrings|M|expand around center|Count variant|
longest-palindromic-subsequence|Longest Palindromic Subsequence|M|interval DP on string|LCS with its reverse|
interleaving-string|Interleaving String|M|two-string boolean DP|Index arithmetic|
distinct-subsequences|Distinct Subsequences|H|counting two-string DP|Counting, not optimizing|
word-break-ii|Word Break II|H|DP + backtracking|Generate all answers|s
shortest-common-supersequence|Shortest Common Supersequence|H|LCS + reconstruct|Walk back the table|s
regular-expression-matching|Regular Expression Matching|H|pattern DP|Star means zero or more|t
wildcard-matching|Wildcard Matching|H|pattern DP|Compare with regex DP|s"""

WEEKS[26] = """best-time-to-buy-and-sell-stock-with-transaction-fee|Best Time to Buy and Sell Stock with Transaction Fee|M|state machine DP|Hold / free states|b
best-time-to-buy-and-sell-stock-iii|Best Time to Buy and Sell Stock III|H|state DP with k=2|Add a transaction count|t
best-time-to-buy-and-sell-stock-iv|Best Time to Buy and Sell Stock IV|H|state DP with k|Generalize|s
house-robber-iii|House Robber III|M|tree DP (rob, skip) pair|DP on trees|bt
binary-trees-with-factors|Binary Trees With Factors|M|DP + hash map|Count structures|s
number-of-dice-rolls-with-target-sum|Number of Dice Rolls With Target Sum|M|counting DP mod|Bounded counting|
stone-game|Stone Game|M|game DP (score difference)|Minimax as DP|
predict-the-winner|Predict the Winner|M|interval game DP|dp[i][j] over ranges|
stone-game-ii|Stone Game II|M|game DP with M|Extra state|s
guess-number-higher-or-lower-ii|Guess Number Higher or Lower II|M|minimax interval DP|Worst-case cost|
minimum-score-triangulation-of-polygon|Minimum Score Triangulation of Polygon|M|interval DP split point|Try every k|t
minimum-cost-tree-from-leaf-values|Minimum Cost Tree From Leaf Values|M|interval DP / monotonic stack|Two solutions|
minimum-cost-to-cut-a-stick|Minimum Cost to Cut a Stick|H|interval DP on cuts|Sort cuts, add ends|
burst-balloons|Burst Balloons|H|interval DP, last balloon|Think about the last step|t"""

WEEKS[27] = """number-of-1-bits|Number of 1 Bits|E|n & (n-1)|Bit tricks basics|b
counting-bits|Counting Bits|E|DP on bits|i>>1 relation|
reverse-bits|Reverse Bits|E|shift and build|Unsigned handling, JS >>> 0|b
missing-number|Missing Number|E|XOR or sum|XOR cancels pairs|
hamming-distance|Hamming Distance|E|XOR + popcount|Combine two tricks|s
power-of-four|Power of Four|E|bit mask|Mask reasoning|s
find-the-difference|Find the Difference|E|XOR chars|XOR beyond integers|s
xor-operation-in-an-array|XOR Operation in an Array|E|XOR accumulate|Warm-up|s
add-binary|Add Binary|M|carry on strings|Binary addition|
single-number-ii|Single Number II|M|bit counting mod 3|Count each bit|t
single-number-iii|Single Number III|M|XOR + lowest set bit split|Split by a differing bit|
sum-of-two-integers|Sum of Two Integers|M|XOR + carry|Addition without +|
bitwise-and-of-numbers-range|Bitwise AND of Numbers Range|M|common prefix|Shift until equal|t
minimum-flips-to-make-a-or-b-equal-to-c|Minimum Flips to Make a OR b Equal to c|M|per-bit case analysis|Bit by bit|
gray-code|Gray Code|M|i ^ (i>>1)|Pattern recognition|s"""

WEEKS[28] = """implement-trie-prefix-tree|Implement Trie (Prefix Tree)|M|trie node array/map|Build it in both languages|bt
design-add-and-search-words-data-structure|Design Add and Search Words Data Structure|M|trie + DFS for wildcards|Search with branching|
counting-words-with-a-given-prefix|Counting Words With a Given Prefix|E|prefix check|Why a trie helps at scale|s
replace-words|Replace Words|M|trie shortest prefix|Stop at first word end|
longest-word-in-dictionary|Longest Word in Dictionary|M|trie / sort + set|Build by prefixes|s
search-suggestions-system|Search Suggestions System|M|trie or sort + binary search|Two approaches|t
map-sum-pairs|Map Sum Pairs|M|trie with sums|Store aggregates on nodes|
maximum-xor-of-two-numbers-in-an-array|Maximum XOR of Two Numbers in an Array|M|binary trie|Bits + trie together|t
word-search-ii|Word Search II|H|trie + grid backtracking|Prune the search with a trie|t
stream-of-characters|Stream of Characters|H|reverse trie|Store words reversed|s
design-hashset|Design HashSet|E|buckets + chaining|How hashing works inside|b
design-hashmap|Design HashMap|E|buckets + chaining|Same, with values|s
insert-delete-getrandom-o1|Insert Delete GetRandom O(1)|M|array + index map|Swap-with-last delete|b
design-twitter|Design Twitter|M|maps + heap merge|System-flavoured design|
lfu-cache|LFU Cache|H|frequency buckets of lists|Hard design, after LRU|s"""

WEEKS[29] = """sliding-window-maximum|Sliding Window Maximum|H|monotonic deque|Window + monotonic structure|bt
longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit|Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit|M|two monotonic deques|Track max and min|
count-number-of-nice-subarrays|Count Number of Nice Subarrays|M|atMost(k) - atMost(k-1)|Exact-k counting|
subarrays-with-k-different-integers|Subarrays with K Different Integers|H|atMost difference|Hard version of the trick|t
shortest-subarray-with-sum-at-least-k|Shortest Subarray with Sum at Least K|H|prefix sums + monotonic deque|Negatives break plain windows|
constrained-subsequence-sum|Constrained Subsequence Sum|H|DP + monotonic deque|Optimize a DP transition|s
max-value-of-equation|Max Value of Equation|H|deque on transformed value|Rewrite the formula first|s
magnetic-force-between-two-balls|Magnetic Force Between Two Balls|M|binary search on answer (max-min)|Maximize the minimum|
split-array-largest-sum|Split Array Largest Sum|H|binary search on answer|Minimize the maximum|t
find-k-th-smallest-pair-distance|Find K-th Smallest Pair Distance|H|binary search + two pointers count|Count below a guess|s
minimum-number-of-k-consecutive-bit-flips|Minimum Number of K Consecutive Bit Flips|H|greedy + difference array|Lazy flip tracking|s
range-sum-query-mutable|Range Sum Query - Mutable|M|Fenwick / segment tree|Point update, range query|b
count-of-smaller-numbers-after-self|Count of Smaller Numbers After Self|H|merge sort count / BIT|Divide and conquer counting|
my-calendar-ii|My Calendar II|M|sweep with ordered map|Overlap counting|
first-missing-positive|First Missing Positive|H|index as hash (cyclic sort)|O(1)-space hashing|t"""

WEEKS[30] = """roman-to-integer|Roman to Integer|E|map + lookahead|Mock warm-up|b
longest-palindrome|Longest Palindrome|E|count pairs|Mock warm-up|
rotate-array|Rotate Array|M|three reversals|In-place trick|t
majority-element-ii|Majority Element II|M|extended Boyer-Moore|Generalize a known trick|
next-permutation|Next Permutation|M|find pivot + reverse suffix|Pure reasoning|t
find-the-duplicate-number|Find the Duplicate Number|M|Floyd on array indices|Linked-list idea on arrays|
game-of-life|Game of Life|M|in-place state encoding|Encode two states per cell|
string-to-integer-atoi|String to Integer (atoi)|M|parsing + overflow|Edge-case discipline|b
integer-to-roman|Integer to Roman|M|greedy table|Mock speed drill|s
zigzag-conversion|Zigzag Conversion|M|row simulation|Index pattern|s
h-index|H-Index|M|sort or counting|Multiple solutions|
maximum-sum-circular-subarray|Maximum Sum Circular Subarray|M|Kadane max + total - min|Revisit Kadane|t
basic-calculator-ii|Basic Calculator II|M|stack with precedence|Parsing with a stack|
basic-calculator|Basic Calculator|H|stack for parentheses|Nested parsing|t
text-justification|Text Justification|H|careful simulation|Implementation stamina|s"""
