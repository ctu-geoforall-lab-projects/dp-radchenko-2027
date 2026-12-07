from grass.tools import Tools
tools = Tools()

# Import grass.script for managing the computational region
import grass.script

# Use the temporary region context manager to avoid altering the user's computational region
with grass.script.RegionManager():
    # Set the computational region to match the boundary_state vector
    tools.g_region(vector="boundary_state")

# Find the nearest hospital for each school and record the distance
tools.v_distance(
    **{"from": "schools", "to": "hospitals", "upload": "dist"},
    column="dist",
    output="bench_schools_distance"
)
