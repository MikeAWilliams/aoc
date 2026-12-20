# I think the thing to do is compute the adjacency of every element in the graph
# Anything with less than 4 neighbors is on an edge. so delete it and update the adjacency count
# now you have a new edge, find and delete it by the same less than 4 neighbors rule
# evenutally you should have just one element with 4 neighbors and that is the middle
