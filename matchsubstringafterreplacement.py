
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        # Store only direct replacements
        allowed = set()

        for old, new in mappings:
            allowed.add((old, new))

        n = len(s)
        m = len(sub)

        # Check every possible substring
        for i in range(n - m + 1):
            valid = True

            for j in range(m):
                a = sub[j]
                b = s[i + j]

                # Same character OR one direct replacement
                if a != b and (a, b) not in allowed:
                    valid = False
                    break

            if valid:
                return True

        return False
