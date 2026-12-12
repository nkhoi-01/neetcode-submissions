class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # ///
        # **Quick Sort approach**
        # ///
        distance = lambda x: x[0]**2 + x[1]**2

        def partition(s, e):
            pivot_idx = e
            pivot_dist = distance(points[pivot_idx])
            left = s

            for i in range(s, e):
                if distance(points[i]) <= pivot_dist:
                    temp = points[left]
                    points[left] = points[i]
                    points[i] = temp
                    left += 1
            
            # Swap between the 'left' point and the pivot point to maintain 
            #  correct relative order from low to high
            temp_pivot = points[pivot_idx]
            points[pivot_idx] = points[left]
            points[left] = temp_pivot

            return left

        start = 0
        end = len(points) - 1
        # k is not index-based
        pivot = len(points)

        while pivot != k:
            # Only perform the partition up until k, no need to be sorted
            pivot = partition(s=start, e=end)
            # k is located in the lower half
            if pivot > k:
                end = pivot - 1
            # k is located in the upper half
            else:
                start = pivot + 1
        
        return points[:pivot]
