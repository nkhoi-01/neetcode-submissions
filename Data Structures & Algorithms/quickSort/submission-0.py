# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.recursionQuickSort(partition=pairs, s=0, e=len(pairs)-1)

    def recursionQuickSort(self, partition, s, e):
        if e - s <= 0:
            return partition

        # Pick right-most pair object as pivot 
        pivot = partition[e]
        left = s

        for i in range(s, e):
            if partition[i].key < pivot.key:
                temp = partition[left]
                partition[left] = partition[i]
                partition[i] = temp
                left += 1

        # Swap the last-accessed greater-than-pivot value at 'left' to the pivot value
        partition[e] = partition[left]
        partition[left] = pivot

        # Partition on the left side
        self.recursionQuickSort(partition=partition, s=s, e=left-1)
        # Partition on the right side
        self.recursionQuickSort(partition=partition, s=left+1, e=e)

        return partition
