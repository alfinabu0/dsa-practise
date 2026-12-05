def find_two_sum_indices(nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)-1):
        for j in range(i+1, len(nums)):
            print(f"checking i={i}, j={j}: {nums[i]} + {nums[j]} = {nums[i]+nums[j]}")
            if nums[i]+nums[j] == target:
                return [i,j]



def find_two_sum_indices_on(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, value in enumerate(nums):
        lookup_value = target - value
        lookup_index = seen.get(lookup_value)
        if lookup_index is not None:
            return [lookup_index, i]
        seen[value] = i

    raise ValueError("no two numbers sum to target")

if __name__ == "main":
    print(find_two_sum_indices_on(nums=[1,2,3,5], target=8))