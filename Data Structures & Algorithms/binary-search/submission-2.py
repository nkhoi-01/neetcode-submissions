class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # ///
        # **Binary Search Approach**
        # ///
        low = 0
        high = len(nums) - 1
        while low <= high:
            # Prevent integer overflow bug for very big int
            mid = low + ((high - low) // 2)
            if nums[mid] < target:
                low = mid + 1
            elif nums[mid] > target:
                high = mid - 1
            else:
                return mid
        
        return -1