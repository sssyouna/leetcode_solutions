class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:

        MOD = 10**9 + 7
        n = len(s)

        prefix_sum = [0] * (n + 1)
        prefix_count = [0] * (n + 1)
        prefix_value = [0] * (n + 1)
        power = [1] * (n + 1)

        for i in range(n):
            d = int(s[i])

            prefix_sum[i + 1] = prefix_sum[i] + d

            prefix_count[i + 1] = prefix_count[i]
            prefix_value[i + 1] = prefix_value[i]

            if d != 0:
                prefix_count[i + 1] += 1
                prefix_value[i + 1] = (
                    prefix_value[i] * 10 + d
                ) % MOD

            power[i + 1] = (power[i] * 10) % MOD

        answer = []

        for l, r in queries:

            suum = prefix_sum[r + 1] - prefix_sum[l]

            count = prefix_count[r + 1] - prefix_count[l]

            x = (
                prefix_value[r + 1]
                - prefix_value[l] * power[count]
            ) % MOD

            answer.append((suum * x) % MOD)

        return answer