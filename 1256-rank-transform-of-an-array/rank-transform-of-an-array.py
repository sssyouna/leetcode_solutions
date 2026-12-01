class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        unique = sorted(set(arr))
        ranks = {}

        for i, value in enumerate(unique):
            ranks[value] = i + 1

        return [ranks[x] for x in arr]