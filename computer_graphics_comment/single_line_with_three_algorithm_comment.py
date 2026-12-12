# Import matplotlib for plotting
import matplotlib.pyplot as plt
# Import time for performance measurement
import time


# Function: dda_round_m
# Purpose: DDA with rounded slope
def dda_round_m(x1, y1, x2, y2):

    dx = x2 - x1  # Delta x
    dy = y2 - y1  # Delta y

    x_points = []
    y_points = []

    # Handle vertical line
    if dx == 0:

        if y1 > y2:
            y1, y2 = y2, y1  # Swap

        y = y1

        while y <= y2:

            x_points.append(round(x1))
            y_points.append(round(y))

            y += 1

        return x_points, y_points

    m = dy / dx  # Compute slope
    m = round(m) # Round slope

    # Case 1: |m| <= 1
    if abs(dy) <= abs(dx):

        if x1 > x2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        x = x1
        y = y1

        while x <= x2:

            x_points.append(round(x))
            y_points.append(round(y))

            x += 1      # Increment x
            y += m      # Increment y by rounded slope


    else:
        # Case 2: |m| > 1
        if y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        m = dx / dy
        m = round(m)  # Round inverse slope

        x = x1
        y = y1

        while y <= y2:

            x_points.append(round(x))
            y_points.append(round(y))

            y += 1      # Increment y
            x += m      # Increment x

    return x_points, y_points



# Function: dda_keep_float
# Purpose: DDA with floating point slope for better accuracy
def dda_keep_float(x1, y1, x2, y2):

    dx = x2 - x1
    dy = y2 - y1

    x_points = []
    y_points = []

    

    # Case 1: |m| <= 1
    if abs(dy) <= abs(dx):

        if x1 > x2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        m = dy / dx  # Float slope

        x = x1
        y = float(y1)  # Float accumulation

        while x <= x2:

            x_points.append(round(x))
            y_points.append(round(y))

            x += 1      # Integer x
            y += m      # Float y


    else:
        # Case 2: |m| > 1
        if y1 > y2:
            x1, x2 = x2, x1
            y1, y2 = y2, y1

        dx = x2 - x1
        dy = y2 - y1

        m = dx / dy  # Float inverse slope

        x = float(x1)  # Float x
        y = y1

        while y <= y2:

            x_points.append(round(x))
            y_points.append(round(y))

            y += 1      # Integer y
            x += m      # Float x

    return x_points, y_points



# Function: line_formula
# Purpose: Explicit line equation y = mx + c
def line_formula(x1, y1, x2, y2):

    x_points = []
    y_points = []


    m = (y2 - y1) / (x2 - x1)  # Slope
    c = y1 - m * x1            # Intercept

    # Iterate over x range
    for x in range(
        min(x1, x2),
        max(x1, x2) + 1
    ):

        y = c + m * x  # Compute y from equation

        x_points.append(x)
        y_points.append(y)

    return x_points, y_points



# Input
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))

x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))


# Time and generate with all three algorithms

# DDA round m
start_time = time.perf_counter()

round_m_x, round_m_y = dda_round_m(
    x1, y1, x2, y2
)

end_time = time.perf_counter()

round_m_time = end_time - start_time


# DDA float
start_time = time.perf_counter()

float_x, float_y = dda_keep_float(
    x1, y1, x2, y2
)

end_time = time.perf_counter()

float_time = end_time - start_time


# Line formula
start_time = time.perf_counter()

formula_x, formula_y = line_formula(
    x1, y1, x2, y2
)

end_time = time.perf_counter()

formula_time = end_time - start_time


# Display results
print(
    f"Pixels generated roundm: {len(round_m_x)}"
)

print(
    f"Execution time roundm  : "
    f"{round_m_time:.9f} seconds"
)



print(
    f"Pixels generated float: {len(float_x)}"
)

print(
    f"Execution time  float : "
    f"{float_time:.9f} seconds"
)



print(
    f"Pixels generated formula: {len(formula_x)}"
)

print(
    f"Execution time formula  : "
    f"{formula_time:.9f} seconds"
)



# Visualization
plt.figure(figsize=(10, 10))



# Plot DDA round m
plt.scatter(
    round_m_x,
    round_m_y,
    s=25,
    marker='o',
    color='blue',
    label="DDA - Round m"
)



# Plot DDA float
plt.scatter(
    float_x,
    float_y,
    s=25,
    marker='x',
    color='red',
    label="DDA - Keep Float"
)



# Plot line formula
plt.scatter(
    formula_x,
    formula_y,
    s=30,
    marker='o',
    color='green',
    label="y = mx + c"
)



# Set margins
margin = 20

plt.xlim(
    min(x1, x2) - margin,
    max(x1, x2) + margin
)

plt.ylim(
    min(y1, y2) - margin,
    max(y1, y2) + margin
)

plt.xlabel("X-axis")
plt.ylabel("Y-axis")


plt.grid(True)

plt.axis("equal")

plt.legend()

plt.show()

