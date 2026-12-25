Complexity: time O(n), number of paused calls O(h), which is log(n) if balanced and n in the worst case

I didn't see how to check 2 trees at once. Move through both together, p.left with q.left and p.right with p.right and ask the same question about each pair. Tool is one function for two nodes