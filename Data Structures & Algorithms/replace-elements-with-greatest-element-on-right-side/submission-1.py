class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # new_list = []
        # for i in range(len(arr)):
        #     if i == len(arr) - 1:
        #         new_list.append(-1)
        #     else:
        #         new_list.append(max(arr[i+1:]))
        # return new_list

        max_so_far = -1
        for i in range(len(arr) -1, -1, -1):
            current = arr[i]
            arr[i] = max_so_far
            max_so_far = max(max_so_far, current)
        return arr

        