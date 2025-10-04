import math
import matplotlib.pyplot as plt

def generate_circle(cx, cy, r, num_points=100):
    return [(cx + r * math.cos(2 * math.pi * i / num_points),
             cy + r * math.sin(2 * math.pi * i / num_points)) for i in range(num_points)]

def compute_overlap_area(d, r):
    if d >= 2 * r:
        return 0
    ratio = max(min(d / (2 * r), 1), -1)
    part1 = 2 * r**2 * math.acos(ratio)
    part2 = (d / 2) * math.sqrt(4 * r**2 - d**2)
    return part1 - part2

# Parameters
r = 5
C1 = (0, 0)
C2 = (6, 0)  # Change this to test overlap

# Generate circles
circle1 = generate_circle(*C1, r)
circle2 = generate_circle(*C2, r)

# Compute distance and areas
dx, dy = C2[0] - C1[0], C2[1] - C1[1]
d = math.hypot(dx, dy)
area_circle = math.pi * r**2
overlap = compute_overlap_area(d, r)
union_area = 2 * area_circle - overlap

# Plot
x1, y1 = zip(*circle1)
x2, y2 = zip(*circle2)
plt.figure(figsize=(6,6))
plt.fill(x1, y1, alpha=0.5, label='Buffer 1')
plt.fill(x2, y2, alpha=0.5, label='Buffer 2')
plt.axis('equal')
plt.legend()
plt.title('Two Buffers with Overlap')
plt.show()

# Summary
print(f"Radius: {r}")
print(f"Distance between centers: {d:.2f}")
print(f"Overlap area: {overlap:.2f}")
print(f"Union (dissolved) area: {union_area:.2f}")