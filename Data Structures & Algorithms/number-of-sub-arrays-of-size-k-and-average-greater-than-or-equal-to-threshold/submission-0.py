class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        cnt = 0
        L = 0
        sum = 0
        
        for R in range(len(arr)):
            if R - L + 1 < k:
                sum += arr[R]
                continue
            if R - L + 1 == k:
                sum += arr[R]
            if R - L + 1 > k:
                sum = sum - arr[L] + arr[R]
                L += 1
            if sum / k >= threshold:
                cnt += 1
        
        return cnt