class Solution:
    def decodeString(self, s: str) -> str:
        st = []

        for ch in s :
            if ch == ']' :
                temp = ''
                while st and st[-1] != '[':
                    temp = st.pop() + temp
                # print(st , temp )
                st.pop()
                no = ''
                while  st and st[-1].isdigit():
                    no =  st.pop() + no 
                 
                if no !=  '':
                    temp = int(no) * temp 
                st.append(temp)
            else:
                st.append(ch)
        return "".join(st)
                

