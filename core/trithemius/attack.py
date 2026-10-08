from core.alphabets import ALPHABETS
from core.trithemius.cipher import TrithemiusKey, TrithemiusKeyMode


class KnownPlaintextAttack:
    def _compute_shifts(
        self, plaintext: str, ciphertext: str
    ) -> list[tuple[int, int, int]]:
        # (position, shift, alphabet_size)
        shifts: list[tuple[int, int, int]] = []
        pos = 0
        for p_char, c_char in zip(plaintext, ciphertext):
            for upper, lower in ALPHABETS:
                n = len(upper)
                if p_char in upper and c_char in upper:
                    p_idx = upper.index(p_char)
                    c_idx = upper.index(c_char)
                    shifts.append((pos, (c_idx - p_idx) % n, n))
                    pos += 1
                    break
                elif p_char in lower and c_char in lower:
                    p_idx = lower.index(p_char)
                    c_idx = lower.index(c_char)
                    shifts.append((pos, (c_idx - p_idx) % n, n))
                    pos += 1
                    break
        return shifts

    def _solve_linear(self, A: int, B: int, M: int) -> list[int]:
        import math
        A %= M
        B %= M
        g = math.gcd(A, M)
        if B % g != 0:
            return []
        if g == M:
            return list(range(M))
        
        a = A // g
        b = B // g
        m = M // g
        x0 = (b * pow(a, -1, m)) % m
        return [x0 + k * m for k in range(g)]

    def attack_linear(self, plaintext: str, ciphertext: str) -> TrithemiusKey | None:
        shifts = self._compute_shifts(plaintext, ciphertext)
        if len(shifts) < 2:
            return None

        p1, k1, n1 = shifts[0]
        p2, k2, n2 = shifts[1]
        n = n1

        dp = (p2 - p1) % n
        dk = (k2 - k1) % n

        for a in self._solve_linear(dp, dk, n):
            b = (k1 - a * p1) % n
            key = TrithemiusKey(TrithemiusKeyMode.LINEAR, a=a, b=b)
            if all(key.get_shift(pos, nn) == shift for pos, shift, nn in shifts):
                return key

        return None

    def attack_quadratic(self, plaintext: str, ciphertext: str) -> TrithemiusKey | None:
        shifts = self._compute_shifts(plaintext, ciphertext)
        if len(shifts) < 3:
            return None

        p0, k0, n0 = shifts[0]
        p1, k1, n1 = shifts[1]
        p2, k2, n2 = shifts[2]
        n = n0

        dp10 = (p1 - p0) % n
        dp20 = (p2 - p0) % n
        dk10 = (k1 - k0) % n
        dk20 = (k2 - k0) % n
        s10 = (p1 * p1 - p0 * p0) % n
        s20 = (p2 * p2 - p0 * p0) % n

        D = (s10 * dp20 - s20 * dp10) % n
        E = (dk10 * dp20 - dk20 * dp10) % n

        for a in self._solve_linear(D, E, n):
            rhs1 = (dk10 - a * s10) % n
            for b in self._solve_linear(dp10, rhs1, n):
                if (b * dp20) % n == (dk20 - a * s20) % n:
                    c = (k0 - a * p0 * p0 - b * p0) % n
                    key = TrithemiusKey(TrithemiusKeyMode.QUADRATIC, a=a, b=b, c=c)
                    if all(key.get_shift(pos, nn) == shift for pos, shift, nn in shifts):
                        return key
        return None

    def recover_keyword(self, plaintext: str, ciphertext: str) -> TrithemiusKey | None:
        shifts = self._compute_shifts(plaintext, ciphertext)
        if not shifts:
            return None

        keyword_chars: list[str] = []
        for _, shift, n in shifts:
            for upper, lower in ALPHABETS:
                if len(upper) == n:
                    keyword_chars.append(upper[shift])
                    break

        if not keyword_chars:
            return None

        keyword_str = "".join(keyword_chars)
        for length in range(1, len(keyword_str) + 1):
            candidate = keyword_str[:length]
            if all(
                keyword_str[i] == candidate[i % length] for i in range(len(keyword_str))
            ):
                return TrithemiusKey(TrithemiusKeyMode.KEYWORD, keyword=candidate)
        return None
