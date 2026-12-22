class CountSquares: 

    def __init__(self):
        self.points = defaultdict(int) # count points (x,y)

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1 

    def count(self, point: List[int]) -> int:
        res = 0 
        px,py = point
        for x, y in self.points.keys():
            # diagonal #(consider off diagonal or main as example poinst ) 
            # check and not 4 same points are rect / sq 
            if abs(px - x) != abs(py -y ) or px == x or py == y :
                continue # not valid 
            # if valid diagonal exists means add 
            # the other two points count to get ans 
            # if other 2 points not exists then 0 will be there
            res += self.points.get((x, py), 0) * self.points.get((px, y), 0) * self.points[(x,y)] # also their count 
        return res 


# Your DetectSquares object will be instantiated and called as such:
# obj = DetectSquares()
# obj.add(point)
# param_2 = obj.count(point)