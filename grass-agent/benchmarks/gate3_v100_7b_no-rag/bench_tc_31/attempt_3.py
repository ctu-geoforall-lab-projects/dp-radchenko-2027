from grass.tools import Tools
tools = Tools()

# Create a convex hull around the hospital points and write it to bench_hospitals_hull
tools.v_convexhull(input="hospitals", output="bench_hospitals_hull", overwrite=True)
