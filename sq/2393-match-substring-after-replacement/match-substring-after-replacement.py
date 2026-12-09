class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        allowed = set()

        for old, new in mappings:
            allowed.add((old, new))

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):

            match = True

            for j in range(m):

                sub_char = sub[j]
                s_char = s[i + j]

                if sub_char == s_char:
                    continue

                if (sub_char, s_char) not in allowed:
                    match = False
                    break

            if match:
                return True

        return False