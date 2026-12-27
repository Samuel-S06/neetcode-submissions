class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # Note: 1-indexed but initialize from 0, 1, ..., n
        # we wanted index = node, 0 is just left unused
        size = [1] * (len(edges) + 1)
        parent = [i for i in range(len(edges) + 1)]

        # we want the parent of a node --> its parent's parent
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        for u, v in edges:
            root_u, root_v = find(u), find(v)

            if root_u == root_v:
                return [u, v]
            
            # make the smaller tree root's parent --> larger tree's root
            if size[root_u] > size[root_v]:
                parent[root_v] = root_u
                size[root_u] += size[root_v]
            else:
                parent[root_u] = root_v
                size[root_v] += size[root_u]
        
        return []


        