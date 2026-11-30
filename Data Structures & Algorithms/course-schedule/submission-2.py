class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph={i:[] for i in range(numCourses)}

        for c,p in prerequisites:
            graph[p].append(c)

        state=[0]*numCourses

        def dfs(node):

            if state[node]==1:
                return False

            if state[node]==2:
                return True

            state[node]=1

            for n in graph[node]:
                if not dfs(n):
                    return False

            state[node]=2
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False

        return True

        