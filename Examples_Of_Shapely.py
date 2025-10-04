#examples of library based buffer calls

#pip install shapely (shapely comes with geopandas)
#https://shapely.readthedocs.io/en/stable/index.html
from shapely.geometry import Point

#pip install matplotlib
#https://matplotlib.org/3.5.3/api/_as_gen/matplotlib.pyplot.html
import matplotlib.pyplot as plt


##### create a point object

#https://shapely.readthedocs.io/en/stable/reference/shapely.Point.html#shapely.Point

p = Point(0,0)

#quad_segs tells Shapely how many straight line segments to use per quarter-circle (90° arc).
#change the second paramter from 16 to something else and observe results
b = p.buffer(20,16)

print (b.area)

#### Plot point and buffer

## get the exterior ring of the buffer
#https://shapely.readthedocs.io/en/stable/reference/shapely.Polygon.html#shapely.Polygon.exterior
x, y = b.exterior.xy
plt.plot(x, y, color='blue')        # buffer outline
plt.fill(x, y, alpha=0.3)           # buffer fill

# Plot all exterior vertices of the buffer
for (px, py) in b.exterior.coords:
    plt.plot(px, py, 'ko')          # black dots for vertices

plt.plot(p.x, p.y, 'ro')            # point
plt.axis('equal')
plt.show()
input("Press Enter to exit...")