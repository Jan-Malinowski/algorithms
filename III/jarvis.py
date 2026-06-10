def direction(a, b, c):
    return (c[0] - a[0]) * (b[1] - a[1]) - (b[0] - a[0]) * (c[1] - a[1])

def jarvis_march(points):
    if len(points) < 3:
        return points
    
    hull = []
    p = points.index(min(points, key=lambda point: point[0]))
    l = p
    
    while True:
        hull.append(points[p])
        q = (p + 1) % len(points)
        for i in range(len(points)):
            d = direction(points[p], points[i], points[q])
            dist_i = (points[i][0] - points[p][0])**2 + (points[i][1] - points[p][1])**2
            dist_q = (points[q][0] - points[p][0])**2 + (points[q][1] - points[p][1])**2
            
            if d > 0 or (d == 0 and dist_i > dist_q):
                q = i
        
        p = q
        if p == l:
            break
            
    return hull