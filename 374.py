class Solution:
    def guessNumber(self, n: int) -> int:
        low = 1
        high = n

        while low <= high:
            mid = (low + high)
            myGuess = guess(mid)

            if myGuess == 0:
                return mid
            elif myGuess == -1:
                high = mid - 1
            else:
                low = mid + 1