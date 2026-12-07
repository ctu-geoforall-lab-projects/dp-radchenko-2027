from grass.tools import Tools

tools = Tools()

# Copy the geology vector map to a new map called bench_geology_copy.
# The geology vector is available in the dataset (listed above).
tools.g_copy(vector="geology,bench_geology_copy")
