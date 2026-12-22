class Solution:
    def simplifyPath(self, path: str) -> str:
        folders = path.split('/')
        st : List[str]= []
        for ch in folders:
            if ch == '' or ch == '.':
                continue
            elif ch == '..' :
                if st:
                    st.pop()
            else:
                st.append(ch)
        
        return "/" + "/".join(st)
