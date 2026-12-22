class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
        obj = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }
        a = []
        for no in digits:
            a.append(obj[no])

        result = [''] 
        for arg in a :
            result  =  [str(x) + str(y) for x in result for y in arg]
        return result 
