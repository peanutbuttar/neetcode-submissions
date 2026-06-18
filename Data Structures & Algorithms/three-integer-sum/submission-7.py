class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []

        nums.sort()

        for i in range(len(nums)-2):
            j = i + 1 
            k = len(nums) - 1
            while j < k:
                threesum = nums[i] + nums[j] + nums[k]
                if threesum == 0:
                    triplet = [nums[i], nums[j], nums[k]]
                    if triplet in ans:
                        j +=1
                        k -= 1
                        continue
                    ans.append(triplet)
                    j +=1
                    k -= 1
                elif threesum < 0:
                    j += 1
                else:
                    k -= 1
        return ans
        