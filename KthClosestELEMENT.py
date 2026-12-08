
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        # Find the starting position of a window of size k.
        left = 0
        right = len(arr) - k

        # Use binary search to find the best window.
        while left < right:
            mid = (left + right) // 2

            # Compare the elements just outside the window.
            if x - arr[mid] > arr[mid + k] - x:
                left = mid + 1
            else:
                right = mid

        # Return the k elements from the best window.
        return arr[left:left + k]


# Time Complexity: O(log(n-k) + k).
# Binary search takes O(log(n-k)) and slicing the result takes O(k).
#
# Space Complexity: O(k) for the returned list.
# The binary search itself uses O(1) extra space.
