from grass.tools import Tools
import tempfile
tools = Tools()

# First, verify that elevation exists and its properties as expected
elevation_info = tools.describe_raster("elevation")
print(f"Elevation info:\n{elevation_info}")

# For a simple 5x5 moving average smoothing of the elevation raster, we can use r.neighbors with method='average'
# However, if such a module is not available or we need more advanced features, we'll explore alternatives.
# Since the pre-fetched manual cards don't include r.neighbors, let's search for it.

# Search for candidate modules that might provide moving average smoothing
r_neighbors = tools.search_modules(query="moving average smoothing 3x3 window")
print(f"Moving average smoothing candidates:\n{r_neighbors}")

# Based on available information and the task requirements:
# We need to smooth elevation with a 5x5 moving average window and output to bench_elevation_smoothed

# If r.neighbors with method=average is not in our pre-fetched manuals, let's try an alternative
# The task says "smooth the elevation raster" which typically implies reducing noise while preserving features.
# For this we can use either:
# 1. r.neighbors with average method (not in pre-fetched)
# 2. Or if needed, r.mapcalc for a simple moving average

# Since I don't see r.neighbors in the pre-fetched manuals and it's not listed, let's check what's available.
# Let me search more specifically for smoothing modules:

r_smoothing = tools.search_modules(query="smoothing moving average filter")
print(f"Smoothing candidates:\n{r_smoothing}")

# Let me also verify if g.region needs adjustment and then proceed with the most appropriate method

# If r.neighbors is available in GRASS but not pre-fetched, it may still be available at runtime.
# Based on the task requirement for a 5x5 moving average window, let's try implementing this.

# For a simple moving average smoothing with window size 5 (2.5 on each side), we need to use r.neighbors
# The method='average' will compute the arithmetic mean in a rectangular window.

# However, since r.neighbors is not explicitly shown in the pre-fetched manuals, I'll check if it exists
# or provide an alternative approach using r.mapcalc with convolution kernel.

import grass.script as script
import grass.tempfile as tempfile_mod

with tempfile_mod.TempRegionManager():
    tools.g_region(raster="elevation")
    
    # Check for r.neighbors availability by attempting to use it
    try:
        smoothed = "bench_elevation_smoothed"
        tools.r_neighbors(input="elevation", output=smoothed, method="average", size="5,5")
        print(f"Successfully created smoothed elevation map: {smoothed}")
    except Exception as e:
        print(f"Error with r.neighbors: {e}")

# If r.neighbors is not available or fails, we can use an alternative approach with r.mapcalc


from grass.tools import Tools
import tempfile
tools = Tools()

# First, verify that elevation exists and its properties as expected
elevation_info = tools.describe_raster("elevation")
print(f"Elevation info:\n{elevation_info}")

# Search for candidate modules that might provide moving average smoothing
r_neighbors = tools.search_modules(query="moving average smoothing 3x3 window")
print(f"Moving average smoothing candidates:\n{r_neighbors}")

# Based on available information and the task requirements:
# We need to smooth elevation with a 5x5 moving average window and output to bench_elevation_smoothed

# If r.neighbors with method=average is not in our pre-fetched manuals, let's try an alternative
# The task says "smooth the elevation raster" which typically implies reducing noise while preserving features.
# For this we can use either:
# 1. r.neighbors with average method (not in pre-fetched)
# 2. Or if needed, r.mapcalc for a simple moving average

# Since I don't see r.neighbors in the pre-fetched manuals and it's not listed, let's check what's available.
# Let me search more specifically for smoothing modules:

r_smoothing = tools.search_modules(query="smoothing moving average filter")
print(f"Smoothing candidates:\n{r_smoothing}")

# Let me also verify if g.region needs adjustment and then proceed with the most appropriate method

# If r.neighbors is available in GRASS but not pre-fetched, it may still be available at runtime.
# Based on the task requirement for a 5x5 moving average window, let's try implementing this.

# For a simple moving average smoothing with window size 5 (2.5 on each side), we
