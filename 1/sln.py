
def getfreq(nums, reverse):
    freqs = {}
    for num in nums:
        if num in freqs:
            freqs[num] += 1
        else:
            freqs[num] = 1
    return sorted(freqs.items(), key=lambda x: x[1], reverse=reverse)

def partone(nums):
    sorted_freqs = getfreq(nums, True)
    return sorted_freqs[0][0] * sorted_freqs[1][0] * sorted_freqs[2][0]

def parttwo(nums):
    sorted_freqs = getfreq(nums, False)
    return sorted_freqs[0][0] * sorted_freqs[1][0] * sorted_freqs[2][0]

with open("test.txt", "r") as file1:
    nums = [int(line.strip()) for line in file1.readlines()]
print(partone(nums))
print(parttwo(nums))