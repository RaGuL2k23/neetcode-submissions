class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        n = len(asteroids)

        st = []
        def collide(a , b ):
            
            val = 0

            if a > -b :
                val = a  
            elif -b > a :
                val = b 

            return val
        for no in asteroids : 
            if len(st) == 0 :
                st.append(no)
            elif (st[-1] > 0 and no < 0) :
                isNoAlive = True 
                while st and st[-1] > 0 and no < 0:
                    prev = st.pop()
                    val = collide(prev , no )
                    # print(st , val )
                    if val == 0 :
                        isNoAlive = False 
                        break 
                    elif val == prev  :
                        st.append(prev)
                        if no != val:
                            isNoAlive = False 
                        break 
                if isNoAlive:
                    st.append(no)
                
            else:
                st.append(no)

        return st 




