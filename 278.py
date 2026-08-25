class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 1
        high = n
        resultado = 0

        while low <= high:
            mid = (low + high) // 2
            guess = isBadVersion(mid)
            
            if guess:
                resultado = mid
                high = mid - 1
            else:
                low = mid + 1
        return resultado