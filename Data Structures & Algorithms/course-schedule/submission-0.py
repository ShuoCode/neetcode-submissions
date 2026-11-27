class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Constructing hash map
        # key is coures, value is a list of all its prerequisites
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visiting = set()

        # dfs to find cycle
        def dfs(crs: int):
            # cycle found
            if crs in visiting:
                return False
            # no cycle
            if preMap[crs] == []:
                return True

            visiting.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            visiting.remove(crs)
            preMap[crs] = []
            return True


        # For each course, run dfs to see whether a circle exists
        for course in range(numCourses):
            if not dfs(course):
                return False

        return True