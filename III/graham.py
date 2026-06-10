from functools import cmp_to_key

def direction(a, b, c):
    return (c[0] - a[0]) * (b[1] - a[1]) - (b[0] - a[0]) * (c[1] - a[1])

def graham_scan(points):
    if len(points) < 3:
        return points
    
    p0 = min(points, key=lambda p: (p[1], p[0]))
    
    def compare(p1, p2):
        if p1 == p0: return -1
        if p2 == p0: return 1
        d = direction(p0, p1, p2)
        
        if d < 0:
            return -1
        elif d > 0:
            return 1
        else:
            dist1 = (p1[0] - p0[0])**2 + (p1[1] - p0[1])**2
            dist2 = (p2[0] - p0[0])**2 + (p2[1] - p0[1])**2
            return -1 if dist1 < dist2 else 1
        
    sorted_points = sorted(points, key=cmp_to_key(compare))

    hull = []
    for p in sorted_points:
        while len(hull) > 1 and direction(hull[-2], hull[-1], p) >= 0:
            hull.pop()
        hull.append(p)
        
    return hull