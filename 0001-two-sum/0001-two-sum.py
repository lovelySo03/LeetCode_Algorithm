class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        ans = 0
        idx1 = 0 
        idx2 = 0
        lst = []
        for i in nums:
            tmp = target - i
        #    print(tmp)
            for j in nums:
                if idx1 != idx2 and j == tmp:
                    lst.append(idx1)
                    lst.append(idx2) 
                    return lst
                idx2+=1
            idx1+=1
            idx2=0
    


            
        