class CountSquares:

    def __init__(self):
        self.ds = defaultdict(int)
        

    def add(self, point: List[int]) -> None:
        self.ds[tuple(point)] += 1
        

    def count(self, point: List[int]) -> int:
        qx, qy = point

        res = 0

        for (x, y), cnt in self.ds.items():
            if abs(x - qx) != abs(y - qy) or x == qx: #not a square
                continue

            res += cnt * self.ds.get((x,qy), 0) * self.ds.get((qx,y), 0)
        return res
        
