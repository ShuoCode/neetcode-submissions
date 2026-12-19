class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        cnt = 0
        pre2crs = {}
        for i in range(numCourses):
            pre2crs[i] = []

        preNumOfCrs= [0] * numCourses
        for crs, pre in prerequisites:
            preNumOfCrs[crs] += 1
            pre2crs[pre].append(crs)

        crsCanBeTaken = []
        for crs in range(numCourses):
            if preNumOfCrs[crs] == 0:
                crsCanBeTaken.append(crs)

        while len(crsCanBeTaken):
            courseTaken = crsCanBeTaken.pop()
            cnt += 1
            for crs in pre2crs[courseTaken]:
                preNumOfCrs[crs] -= 1
                if preNumOfCrs[crs] == 0:
                    crsCanBeTaken.append(crs)

        return False if cnt < numCourses else True