class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(cur, opened, closed):
            if len(cur) == 2 * n:
                res.append(cur)
                return
            if opened < n:
                backtrack(cur + "(", opened + 1, closed)
            if closed < opened:
                backtrack(cur + ")", opened, closed + 1)

        backtrack("", 0, 0)
        return res