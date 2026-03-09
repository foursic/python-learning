# list operations

nums = [ x for x in range(5, 30, 5)]
print(nums)
nums.append(30)
print(nums)
nums.remove(5)
print(nums)
print(f'length: {len(nums)}, first element: {nums[0]}, last element: {nums[-1]}')