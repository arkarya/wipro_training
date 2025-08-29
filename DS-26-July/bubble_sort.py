def bubble_sort(nums):
    n = len(nums)
    for i in range(n):
        swapped = False
        for j in range(1 , n):
            nums[i], nums[j] = nums[j], nums[i]

            swapped = True

    print(nums)


def main():
    bubble_sort([5, 4, 3, 2, 1])

if __name__ == '__main__':
    main()