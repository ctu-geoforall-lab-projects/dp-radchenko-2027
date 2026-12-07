from grass.tools import Tools
import tempfile
import os

tools = Tools()

# Define the 5x5 moving average filter
filter_content = """
TITLE     5x5 moving average
MATRIX    5
1 1 1 1 1
1 1 1 1 1
1 1 1 1 1
1 1 1 1 1
1 1 1 1 1
DIVISOR   25
TYPE      P
"""

# Create a temporary file for the filter
temp_filter_file = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
temp_filter_file.write(filter_content)
temp_filter_file.close()

# Apply the filter using r.mfilter
tools.r_mfilter(input="elevation", output="bench_elevation_smoothed", filter=temp_filter_file.name)

# Clean up the temporary filter file
os.unlink(temp_filter_file.name)
