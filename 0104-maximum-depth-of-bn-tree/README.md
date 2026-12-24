Each node asks its left and right child for their depth. Take the bigger one and add 1 for the node itself, then return that to the parent. An empty tree returns 0, which is where the recursion stops.

Time O(n), every node is visited once. Space O(h), the height of the tree.