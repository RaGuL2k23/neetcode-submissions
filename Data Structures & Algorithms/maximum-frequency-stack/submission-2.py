class FreqStack:

    def __init__(self):
        self.freq = {}
        self.group  = {}
        self.max_freq = 0
    def push(self, val: int) -> None:
        freq_val = self.freq.get(val , 0 ) + 1
        self.freq[val] = freq_val
        self.max_freq = max(self.max_freq , freq_val)
        if freq_val not in self.group:
            self.group[freq_val] = []
        self.group[freq_val].append(val)

    def pop(self) -> int:
        # print(self.max_freq , self.group)
        
        val = self.group[self.max_freq].pop()
        self.freq[val] -= 1 
        if not self.group[self.max_freq]:
            self.max_freq -= 1 
        return val 
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()