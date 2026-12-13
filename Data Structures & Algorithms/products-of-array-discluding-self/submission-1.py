class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        zeroLocations = set()
        product = 1
        for i in range(len(nums)):
            if nums[i] == 0:
                zeroLocations.add(i)
            else:
                product = product * nums[i]
            
        for j in range(len(nums)):
            # does the array have any 0's
            if len(zeroLocations) != 0:
                # is j of the locations that isnt a zero? 
                if j not in zeroLocations:
                    # if the array has zeros, and j isnt a location with a zero, 
                    # then the product of all nums except j must be 0
                    result.append(0)
                else:
                    # does the array have more than one 0?
                    if len(zeroLocations) > 1:
                        # if the array has zeros, and j isnt the only location with a zero
                        # the product of all nums except j must be 0
                        result.append(0)
                    else:
                        # if thr array only has one 0 at j, 
                        # then the product must be the product without any 0's 
                        result.append(product)
            else:
                # if the array doesnt have any 0's,
                # the product is simply the product / nums[j]
                result.append(int(product / nums[j]))
        return result
            