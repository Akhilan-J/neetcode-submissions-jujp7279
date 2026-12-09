class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indegree = [0 for i in range(numCourses)]
        for u,v in prerequisites:
            graph[v].append(u)
            indegree[u] += 1
        q = deque()
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
        order = []
        while q:
            curr = q.popleft()
            order.append(curr)
            for child in graph[curr]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    q.append(child)
        return len(order) == numCourses 

