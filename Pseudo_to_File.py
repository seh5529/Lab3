import math
import matplotlib.pyplot as plt

def Build_Buffer(center_x, center_y, radius, n):
    # center_x, center_y = coordinates of the point to buffer
    # radius = distance outward from the point (circle radius)
    # n = number of vertices used to approximate the circle
    coords = []
 
    for i in range(n):
        # Compute the angle for this vertex (in radians)
        angle = (2 * math.pi * i) / n

        # Use cosine for the horizontal (x) offset from the center
        x = center_x + radius * math.cos(angle)

        # Use sine for the vertical (y) offset from the center
        y = center_y + radius * math.sin(angle)

        # Store this vertex in the list of coordinates
        coords.append((x,y))
        plt.plot(x,y, 'ko')

    coords.append(coords[0])

    # for i in range(len(coords) - 2):
    #     plt.axline(coords[i], coords[i+1], color = "Black")
    return coords    
        
def main():
    coords = Build_Buffer(100,0,50,16)
    xs, ys = zip(*coords)  # separate x and y for plotting
    plt.plot(xs, ys, 'b-', linewidth=2, label="Buffer polygon")
    plt.fill(xs, ys, color="lightblue", alpha=0.5)  # optional fill
    plt.plot(0, 0, 'ro', label="Center point")
    plt.gca().set_aspect("equal")  # keep aspect ratio square
    plt.legend()
    plt.show()
    input("Press Enter to exit...")
    plt.show()
main()