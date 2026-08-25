class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def buscarExtremo(procurarEsquerda):
            low = 0
            high = len(nums) - 1
            resultado = -1

            while low <= high:
                mid = (low + high) // 2
                guess = nums[mid]

                if guess == target:
                    resultado = mid
                    if procurarEsquerda:
                        high = mid - 1
                    else:
                        low = mid + 1
                    
                elif guess > target:
                    high = mid - 1
                else:
                    low = mid + 1
            return resultado

        primeiro = buscarExtremo(True)
        ultimo = buscarExtremo(False)
        return [primeiro, ultimo]