nums = [1, 2, 4, 5]
for x in nums:
    if x % 2 == 0:
        nums.remove(x)
print(nums)

# 删掉 2 之后，后面的元素整体往前挪了一位，循环的下标却继续往后走，正好跳过原来的 4
# 记住这个规律：遍历一个列表的时候，别改它的长度
nums1 = [x for x in nums if x%2 != 0]
print(nums1)