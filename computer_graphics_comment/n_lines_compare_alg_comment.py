# Import matplotlib for plotting
import matplotlib.pyplot as plt
# Import time for performance measurement
import time
# Import random for generating random line coordinates
import random


# Function: dda_keep_float
# Purpose: DDA algorithm with floating point slope (accurate incremental approach)
# |m| <= 1: iterate over x, y += m (float)
# |m| > 1: iterate over y, x += 1/m (float)
# Uses local variable caching (xp_append, yp_append) for performance
def dda_keep_float(x1, y1, x2, y2):

    dx = x2 - x1  # Delta x
    dy = y2 - y1  # Delta y

    x_points = []  # Result x coordinates
    y_points = []  # Result y coordinates

    # Cache append methods for performance
    xp_append = x_points.append
    yp_append = y_points.append

    
    # Case 1: |slope| <= 1, iterate along x axis
    if abs(dy) <= abs(dx):

        # Ensure left to right
        if x1 > x2:
            x1, x2 = x2, x1  # Swap x
            y1, y2 = y2, y1  # Swap y

        dx = x2 - x1
        dy = y2 - y1

        m = dy / dx  # Slope
        steps = dx   # Number of steps

        y0 = float(y1)  # Initial y as float

        # Generate points
        for i in range(steps + 1):
            xp_append(round(x1 + i))           # x is integer
            yp_append(round(y0 + i * m))       # y = y0 + i*m

    else:
        # Case 2: |slope| > 1, iterate along y axis
        if y1 > y2:
            x1, x2 = x2, x1  # Swap
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        m = dx / dy  # Inverse slope
        steps = dy   # Number of steps along y

        x0 = float(x1)  # Initial x as float

        # Generate points
        for i in range(steps + 1):
            xp_append(round(x0 + i * m))       # x = x0 + i/m
            yp_append(round(y1 + i))           # y is integer

    return x_points, y_points


# Function: dda_round_m
# Purpose: DDA with rounded slope (integer slope) - simpler but less accurate
def dda_round_m(x1, y1, x2, y2):

    dx = x2 - x1
    dy = y2 - y1

    x_points = []
    y_points = []

    # Cache append methods
    xp_append = x_points.append
    yp_append = y_points.append

    

    # Case 1: |m| <= 1
    if abs(dy) <= abs(dx):

        if x1 > x2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        m = round(dy / dx)  # Round slope to integer
        steps = dx

        y0 = float(y1)

        # Generate points with integer slope
        for i in range(steps + 1):
            xp_append(round(x1 + i))
            yp_append(round(y0 + i * m))

    else:
        # Case 2: |m| > 1
        if y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        m = round(dx / dy)  # Round inverse slope
        steps = dy

        x0 = float(x1)

        # Generate points
        for i in range(steps + 1):
            xp_append(round(x0 + i * m))
            yp_append(y1 + i)

    return x_points, y_points


# Function: line_formula
# Purpose: Explicit line equation y = mx + c
# For each x in range, compute y = m*x + c, round y for pixel
# Note: This is inefficient and can have gaps/accuracy issues
def line_formula(x1, y1, x2, y2):
 
    x_points = []
    y_points = []
 
    dx = x2 - x1
    dy = y2 - y1
 
    

    # Case 1: |m| <= 1 - iterate over x
    if abs(dy) <= abs(dx):

        if x1 > x2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        x = x1

        while x <= x2:

            dx = x2 - x1
            dy = y2 - y1
            m = dy / dx        # Compute slope
            c = y1 - m * x1    # Compute intercept

            y = m * x + c      # Compute y

            x_points.append(x)
            y_points.append(round(y))

            x += 1

    else:
        # Case 2: |m| > 1 - iterate over y, solve for x
        if y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        y = y1

        while y <= y2:

            dx = x2 - x1
            dy = y2 - y1
            m = dx / dy        # Inverse slope
            c = x1 - m * y1    # Intercept in terms of x

            x = m * y + c      # Compute x

            x_points.append(round(x))
            y_points.append(y)

            y += 1

    return x_points, y_points



# Function: bresenham_line
# Purpose: Bresenham's Line Algorithm - integer arithmetic, optimal
# Uses decision parameter d = 2*dy - dx, no floating point multiplication
# Handles steep lines by swapping coordinates
def bresenham_line(x1, y1, x2, y2):

    x_points = []
    y_points = []

    dx = x2 - x1
    dy = y2 - y1

    

    # Handle steep lines (|m| > 1) by transposing
    steep = abs(dy) > abs(dx)

    if steep:

        x1, y1 = y1, x1  # Swap coordinates
        x2, y2 = y2, x2

        dx = x2 - x1
        dy = y2 - y1

    # Ensure left to right
    if x1 > x2:

        x1, x2 = x2, x1  # Swap
        y1, y2 = y2, y1

    dx = x2 - x1
    dy = y2 - y1

    y_direction = 1

    if dy < 0:
        # Negative slope
        y_direction = -1
        dy = -dy  # Make positive

    x = x1
    y = y1

    # Decision parameters
    d = 2 * dy - dx      # Initial decision parameter
    dS = 2 * dy          # Increment when d < 0
    dT = 2 * (dy - dx)   # Increment when d >= 0

    # Plot first point
    if steep:

        x_points.append(y)
        y_points.append(x)
    else:

        x_points.append(x)
        y_points.append(y)

    # Generate remaining points
    while x < x2:

        x = x + 1

        if d < 0:
            # Choose east point
            d = d + dS

        else:
            # Choose north-east (or south-east) point
            y = y + y_direction
            d = d + dT

        # Plot point
        if steep:

            x_points.append(y)
            y_points.append(x)
        else:

            x_points.append(x)
            y_points.append(y)

    return x_points, y_points


# Input
number_of_lines = int(input("Enter number of lines: "))

coordinate_limit = 500  # Coordinate range

# Generate random lines
lines = []

for i in range(number_of_lines):

    x1 = random.randint(0, coordinate_limit)
    y1 = random.randint(0, coordinate_limit)

    x2 = random.randint(0, coordinate_limit)
    y2 = random.randint(0, coordinate_limit)

    lines.append((x1, y1, x2, y2))


# Store results for each algorithm
round_m_results = []
float_results = []
formula_results = []
bresenham_results = []


# Track total time for each algorithm
round_m_total_time = 0
float_total_time = 0
formula_total_time = 0
bresenham_total_time = 0


# Process each line with all algorithms and measure time
for x1, y1, x2, y2 in lines:

    # DDA with rounded slope
    start_time = time.perf_counter()

    round_m_x, round_m_y = dda_round_m(
        x1, y1, x2, y2
    )

    end_time = time.perf_counter()

    round_m_total_time += end_time - start_time

    round_m_results.append(
        (round_m_x, round_m_y)
    )


    # DDA with float slope
    start_time = time.perf_counter()

    float_x, float_y = dda_keep_float(
        x1, y1, x2, y2
    )

    end_time = time.perf_counter()

    float_total_time += end_time - start_time

    float_results.append(
        (float_x, float_y)
    )


    # Line formula y = mx + c
    start_time = time.perf_counter()

    formula_x, formula_y = line_formula(
        x1, y1, x2, y2
    )

    end_time = time.perf_counter()

    formula_total_time += end_time - start_time

    formula_results.append(
        (formula_x, formula_y)
    )


    # Bresenham's algorithm
    start_time = time.perf_counter()

    bresenham_x, bresenham_y = bresenham_line(
        x1, y1, x2, y2
    )

    end_time = time.perf_counter()

    bresenham_total_time += end_time - start_time

    bresenham_results.append(
        (bresenham_x, bresenham_y)
    )




# Sort and display timing results
times = [
    ("Bresenham", bresenham_total_time),
    ("DDA - Keep Float", float_total_time),
    ("DDA - Round m", round_m_total_time),
    ("Line Formula y = mx + c", formula_total_time)
]

times.sort(key=lambda x: x[1])  # Sort by execution time

for i, (name, total_time) in enumerate(times, 1):

    print()
    print(f" {name} : {total_time * 1000:.6f} ms")

print()


# Visualization - compare all algorithms
plt.figure(figsize=(12, 12))


for i in range(number_of_lines):

    x1, y1, x2, y2 = lines[i]

    float_x, float_y = float_results[i]
    round_x, round_y = round_m_results[i]
    formula_x, formula_y = formula_results[i]
    bresenham_x, bresenham_y = bresenham_results[i]

  

    # Plot DDA round m (blue dots)
    plt.scatter(
        round_x,
        round_y,
        s=15,
        color='blue',
        marker='.',
        alpha=0.5,
        label="DDA round" if i == 0 else ""
    )
    # Plot DDA float (red x)
    plt.scatter(
        float_x,
        float_y,
        s=15,
        color='red',
        marker='x',
        alpha=0.5,
        label="DDA float" if i == 0 else ""
    )

    # Plot line formula (green dots)
    plt.scatter(
        formula_x,
        formula_y,
        s=15,
        color='green',
        alpha=0.5,
        label="y = mx + c" if i == 0 else ""
    )

    # Plot Bresenham (purple stars)
    plt.scatter(
        bresenham_x,
        bresenham_y,
        s=18,
        color='purple',
        marker='*',
        alpha=0.7,
        label="Bresenham" if i == 0 else ""
    )


plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.title(
    f"Comparison of Line Drawing Algorithms "
    f"({number_of_lines} Random Lines)"
)

plt.grid(True)

plt.axis("equal")

plt.legend()

plt.show()


