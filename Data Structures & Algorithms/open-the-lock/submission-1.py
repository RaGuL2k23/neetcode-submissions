class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        

        deadends = set(deadends)
        start = '0000'

        q = deque([(start,0)])
        # 1000 , 100 , 10 , 1 
        def rotate(node):
            rotations  = [] 
            for i,ch in enumerate(node):
                arr = list(node)                
                if arr[i] == '0':
                    arr[i] = '9'
                    rotations.append("".join( arr.copy() ) )
                else:
                    no = int(ch) - 1 
                    no = no%10 
                    arr[i] = str(no)
                    rotations.append("".join( arr.copy() ) )

                no = int(ch) + 1 
                no = no%10 
                arr[i] = str(no)
                rotations.append("".join( arr.copy() ) )
            return rotations
        visited = set()
        while q :
            node , count = q.popleft()

            if node in visited or node in deadends:
                continue
            visited.add(node)
            if node == target:
                # print(node , count)
                return count 
            rotations = rotate(node)
            for rotation in rotations: 
                q.append( (rotation , count+1) )

        # print(rotate(start))
        return -1 