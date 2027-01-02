#Problem 2

# We can binary search directly for the starting index of the k-length window. 
# For any starting index m, we compare the distances of arr[m] and arr[m + k] to x. 
# If arr[m + k] is closer, the window should shift right; otherwise, it should stay or shift left. 
# This narrows down the optimal starting position.


#T: O(log(n-k) + k)
#S: O(1), Where k is the total number of lists and n is the total number of nodes across k lists.

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr)-k

        while l < r:
            m = (l + r) // 2

            distS = x - arr[m]
            distE = arr[m+k] - x

            if distS > distE:
                l = m + 1

            else:
                r = m

        res = []
        for i in range(l, l+k):
            res.append(arr[i])

        return res
