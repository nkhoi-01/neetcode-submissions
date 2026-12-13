class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # ///
        # **Bucket sort approach**
        # ///
        frequency_arr = [0, 0, 0]
        for n in nums:
            frequency_arr[n] += 1

        cur_pos = 0
        for n in range(len(frequency_arr)):
            for i in range(frequency_arr[n]):
                nums[cur_pos] = n
                cur_pos += 1

        return nums