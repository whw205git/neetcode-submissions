class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)

        low, high, half = 0, m, (m + n + 1) // 2
        while low <= high:
            i = (low + high) // 2
            j = half-i

            a_left = nums1[i-1] if i > 0 else float("-inf")
            a_right = nums1[i] if i < m else float("inf")
            b_left = nums2[j-1] if j > 0 else float("-inf")
            b_right = nums2[j] if j < n else float("inf")

            if a_left <= b_right and b_left <= a_right:
                # correct split
                if (m+n) % 2:
                    return max(a_left, b_left) # odd number 
                else:
                    return (max(a_left, b_left) + min(a_right, b_right)) / 2
            elif a_left > b_right:
                # smaller numbers are in nums2
                high = i - 1
            else: 
                low = i + 1

