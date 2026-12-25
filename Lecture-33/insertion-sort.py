INPUT_FILE = "Lecture-33/insertion-sort.in"
OUTPUT_FILE = "Lecture-33/insertion-sort.out"

nums = None 

with open(INPUT_FILE,"r") as file: 
    nums = list(map(int,file.readline().split()))

# Algorithm: 
# 1. iterate over all the elements in the list starting from the element at index-1 (assuing index-0 is the first element) 
# 2. for every element that you pick compare it with the previous element 
# 3. if element > previous element than add it after the previous element 
# 4. else: shift the previous element to the right and move to the next element to the left 
# 5. continue this until you reach the begining 
# and add the new element wherever you have stopped 
def insertion_sort(nums):
    for i in range(1,len(nums)): 
        previous = i-1
        current = nums[i] 
        while previous >= 0 and nums[previous] > current: 
            # shift it to right 
            nums[previous+1] = nums[previous]
            # move to next previous 
            previous -= 1 
        # placing current right after smallest number than current 
        nums[previous+1] = current 
    return nums 

with open(OUTPUT_FILE,"w") as file: 
    sorted_nums = insertion_sort(nums)
    print(*sorted_nums,file=file)