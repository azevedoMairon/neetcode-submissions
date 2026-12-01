class TimeMap:

    def __init__(self):
        self.data = {}
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = [(timestamp, value)]
        else: 
            self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ""

        stored = self.data[key]
        l, r = 0, len(stored) - 1
        res = ""

        while l <= r:
            mid = (l + r) // 2

            if stored[mid][0] <= timestamp:
                res = stored[mid][1]   
                l = mid + 1
            else:
                r = mid - 1

        return res