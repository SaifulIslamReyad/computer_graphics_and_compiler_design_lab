# Import matplotlib for plotting rasterized lines
import matplotlib.pyplot as plt
# Import random for generating random line endpoints
import random
# Import time for performance measurement
import time


# Function: dda_round_m
# Purpose: Digital Differential Analyzer (DDA) line drawing algorithm with rounded slope
# Approach: Compute slope m = dy/dx, round it, then use incremental steps
# |m| <= 1: iterate over x, y increases by rounded m each step
# |m| > 1: iterate over y, x increases by 1/m (rounded appropriately)
# Uses integer pixel coordinates via round()
def dda_round_m(x1, y1, x2, y2):

    dx = x2 - x1  # Difference in x
    dy = y2 - y1  # Difference in y

    x_points = []  # List to store x coordinates of pixels
    y_points = []  # List to store y coordinates of pixels

    # Handle vertical line case (dx == 0)
    if dx == 0:

        # Ensure we go from lower y to higher y
        if y1 > y2:
            y1, y2 = y2, y1  # Swap endpoints

        y = y1
        # Draw vertical line
        while y <= y2:
            x_points.append(round(x1))  # x is constant
            y_points.append(round(y))   # y varies
            y += 1

        return x_points, y_points

    # Compute slope m = dy/dx
    m = dy / dx
    m = round(m)  # Round slope to nearest integer

    # Case 1: |m| <= 1 - iterate along x axis (less steps in y)
    if abs(dy) <= abs(dx):

        # Ensure we draw from left to right
        if x1 > x2:
            x1, x2 = x2, x1  # Swap
            y1, y2 = y2, y1

        x = x1
        y = y1

        # Increment along x axis
        while x <= x2:

            x_points.append(round(x))
            y_points.append(round(y))

            x += 1      # Move to next x
            y += m      # Increment y by rounded slope

    # Case 2: |m| > 1 - iterate along y axis
    else:

        # Ensure we draw from bottom to top
        if y1 > y2:
            x1, x2 = x2, x1  # Swap
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        # Compute slope in terms of dx/dy
        m = dx / dy

        m = round(m)  # Round

        x = x1
        y = y1

        # Increment along y axis
        while y <= y2:

            x_points.append(round(x))
            y_points.append(round(y))

            y += 1      # Move to next y
            x += m      # Increment x by slope

    return x_points, y_points


# Function: dda_keep_float
# Purpose: DDA algorithm keeping slope as float (more accurate) before rounding
# Uses real arithmetic for y (or x) increment: y += m where m = dy/dx (float)
# Rounds pixel coordinates at the time of plotting
def dda_keep_float(x1, y1, x2, y2):

    dx = x2 - x1
    dy = y2 - y1

    x_points = []
    y_points = []

    # Handle vertical line
    if dx == 0:

        if y1 > y2:
            y1, y2 = y2, y1

        y = y1

        while y <= y2:

            x_points.append(round(x1))
            y_points.append(round(y))

            y += 1

        return x_points, y_points

    # Case 1: |m| <= 1
    if abs(dy) <= abs(dx):

        if x1 > x2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        m = dy / dx  # Float slope

        x = x1
        y = float(y1)  # Use float for accumulation

        while x <= x2:

            # Round coordinates for pixel
            x_points.append(round(x))
            y_points.append(round(y))

            x += 1      # Integer step in x
            y += m      # Float increment in y (more precise)

    # Case 2: |m| > 1
    else:

        if y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1


        m = dx / dy  # Float inverse slope

        x = float(x1)  # Float for x
        y = y1

        while y <= y2:

            x_points.append(round(x))
            y_points.append(round(y))

            y += 1      # Integer step in y
            x += m      # Float increment in x

    return x_points, y_points



# Parameters for testing
nl = 100  # Number of random lines

w = 600   # Canvas width
h = 600   # Canvas height

# Generate random lines
lines = []

for i in range(nl):

    # Starting point
    x1 = random.randint(0, w)
    y1 = random.randint(0, h)

    # Ending point
    x2 = random.randint(0, w)
    y2 = random.randint(0, h)

    lines.append((x1, y1, x2, y2))



# Process all lines with DDA (float version)
all_lines = []

total_pixels = 0

start_time = time.perf_counter()  # Start timing

# Generate pixels for each line
for x1, y1, x2, y2 in lines:

    x_points, y_points = dda_keep_float(
        x1, y1,
        x2, y2
    )

    all_lines.append(
        (x_points, y_points)
    )

    total_pixels += len(x_points)  # Count total pixels

end_time = time.perf_counter()  # End timing

# Compute execution time
dda_time = end_time - start_time

# Output performance metrics
print(f"Number of lines       : {nl}")
print(f"Total pixels generated: {total_pixels}")
print(f"DDA execution time    : {dda_time:.6f} seconds")


print(
    f"Average time per line : "
    f"{(dda_time / nl) * 1000:.6f} ms"
)



# Visualization
plt.figure(figsize=(10, 10))

# Plot each line
for x_points, y_points in all_lines:

    plt.scatter(
        x_points,
        y_points,
        s=1  # Small point size
    )


plt.xlim(0, w)
plt.ylim(0, h)

plt.xlabel("X-axis")
plt.ylabel("Y-axis")


plt.grid(True)      # Show grid

plt.axis("equal")   # Equal aspect ratio


plt.show()

