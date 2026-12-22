class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        phone = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz"
}       

        if not digits:
            return []
        prev = ''
        res = ['']
        for d in digits:
            cur = phone[d]
            new_res = []
            for ch in res :
                for ch2 in cur: 
                    new_res.append(ch+ch2)
            res = new_res
        
        return res 
