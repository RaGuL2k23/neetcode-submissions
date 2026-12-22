class Solution:
    def calPoints(self, operations: List[str]) -> int:
        st = []
        
        for no in operations:

            if no.isdigit():
                st.append(int(no))
            elif no[0] == '-':
                no = no[1:]
                st.append(int(no)* -1 )
            elif no == '+':
                st.append(st[-1] + st[-2])
            elif no == 'C':
                st.pop()
            elif no == 'D':
                st.append(st[-1]*2)
            print(st , no , no.isdigit() )
        return sum(st)