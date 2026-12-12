# Import matplotlib for visualization
import matplotlib.pyplot as plt
# Import time for performance measurement
import time


# Function: plot_circle_points
# Purpose: Apply 8-way symmetry to generate all circle points from first octant
def plot_circle_points(xc, yc, x, y, points):
    points.extend([
        (xc + x, yc + y),      # Octant 1
        (xc - x, yc + y),      # Octant 2
        (xc + x, yc - y),      # Octant 4
        (xc - x, yc - y),      # Octant 3
        (xc + y, yc + x),      # Octant 1 (diagonal)
        (xc - y, yc + x),      # Octant 2
        (xc + y, yc - x),      # Octant 4
        (xc - y, yc - x)       # Octant 3
    ])



# Function: bresenham_circle_shift
# Purpose: Bresenham's Circle Algorithm using bit shifting for efficiency
# Bit shift x << 1 is equivalent to 2*x, x << 2 equivalent to 4*x (faster multiplication)
# Decision parameter d = 3 - 2*r rewritten as 3 - (r << 1)
def bresenham_circle_shift(xc, yc, r):
    x = 0        # Relative x
    y = r        # Relative y

    # Initial decision parameter with bit shift: d = 3 - 2*r
    d = 3 - (r << 1)

    points = []

    while x <= y:
        # Plot symmetric points
        plot_circle_points(xc, yc, x, y, points)

        if d < 0:
            # Choose (x+1,y): d = d + 4*x + 6
            d = d + (x << 2) + 6

        else:
            # Choose (x+1,y-1): d = d + 4*(x-y) + 10
            d = d + ((x - y) << 2) + 10
            y -= 1  # Decrement y

        x += 1  # Increment x

    return points



# Function: midpoint_circle_shift
# Purpose: Midpoint Circle Algorithm with bit shifting for multiplication
def midpoint_circle_shift(xc, yc, r):
    x = 0      # Relative x
    y = r      # Relative y

    p = 1 - r  # Initial decision parameter

    points = []

    while x <= y:
        # Plot symmetric points
        plot_circle_points(xc, yc, x, y, points)

        x += 1  # Increment x

        if p < 0:
            # Choose (x+1,y): p = p + 2*x + 1
            p = p + (x << 1) + 1

        else:
            # Choose (x+1,y-1): p = p + 2*(x-y) + 1
            y -= 1
            p = p + ((x - y) << 1) + 1

    return points



# Number of circles to generate for performance testing
N = 5000

bres_circles = []
mid_circles = []


# Benchmark Bresenham's algorithm
start = time.perf_counter()

for i in range(N):
    # Generate positions in grid pattern with varying radius
    xc = 250 + (i % 10) * 30  # Grid columns
    yc = 250 + (i // 10) * 30  # Grid rows
    r = 20 + (i % 50)         # Varying radius

    points = bresenham_circle_shift(xc, yc, r)
    bres_circles.append(points)

bres_time = time.perf_counter() - start


# Benchmark Midpoint algorithm
start = time.perf_counter()

for i in range(N):
    xc = 250 + (i % 10) * 30
    yc = 250 + (i // 10) * 30
    r = 20 + (i % 50)

    points = midpoint_circle_shift(xc, yc, r)
    mid_circles.append(points)

mid_time = time.perf_counter() - start


# Display performance results
print(f"Number of circles : {N}")

print(f"\nBresenham Time    : {bres_time:.8f} seconds")
print(f"Midpoint Time     : {mid_time:.8f} seconds")

# Optional average times (commented in original)
# print(f"\nBresenham Average : {(bres_time / N) * 1e6:.4f} µs/circle")
# print(f"Midpoint Average  : {(mid_time / N) * 1e6:.4f} µs/circle")


# Visualize Bresenham circles
plt.figure(figsize=(10, 10))

for points in bres_circles:
    x, y = zip(*points)
    plt.scatter(x, y, s=1)

plt.title(f"{N} Circles - Bresenham Algorithm (Bit Shift)")
plt.xlabel("X")
plt.ylabel("Y")
plt.axis("equal")
plt.grid(True)

plt.show()


# Visualize Midpoint circles
plt.figure(figsize=(10, 10))

for points in mid_circles:
    x, y = zip(*points)
    plt.scatter(x, y, s=1)

plt.title(f"{N} Circles - Midpoint Algorithm (Bit Shift)")
plt.xlabel("X")
plt.ylabel("Y")
plt.axis("equal")
plt.grid(True)

plt.show()

