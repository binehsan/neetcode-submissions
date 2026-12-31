import itertools
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        solns = itertools.permutations(nums,2)
        for soln in solns:
            if sum(soln) == target:
                noindx = []
                i1 = nums.index(soln[0])
                noindx.append(i1)

                i2 = nums.index(soln[1])
                while i2 in noindx:
                    nums.pop(i2)
                    i2 = nums.index(soln[1]) +1
                return [i1, i2]

        
        