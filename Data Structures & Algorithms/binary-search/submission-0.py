class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1
        mid = (right + left) // 2
        while left <= right:
            if target < nums[mid]:
                right = mid - 1
                mid = (right + left) // 2
            elif target > nums[mid]:
                left = mid + 1
                mid = (right + left) // 2
            elif nums[mid] == target:
                return mid
        return -1

            