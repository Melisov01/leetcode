the idea is to compare two lists and like with real life queues moves only the one that was called, in our case the smaller one since we are sorting, the bigger one stays and waits for its turn

The main thing was to keep track of pointers and move to the next pointer to not override the value, which was done with tail = tail.next 