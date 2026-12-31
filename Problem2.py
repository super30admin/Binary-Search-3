# PROBLEM 658. FIND K CLOSEST ELEMENTS
# TIME COMPLEXITY: O(log (N-K) + K) where N is the number of elements in the array 
# and K is the size of the answer
# SPACE COMPLEXITY: O(1)

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        low = 0
        high = len(arr) - k

        while low < high:
            mid = (low + high) // 2

            if x - arr[mid] > arr[mid + k] - x:
                low = mid + 1
            else:
                high = mid

        return arr[low:low + k]