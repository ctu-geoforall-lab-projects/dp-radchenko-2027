from grass.tools import Tools

tools = Tools()

# Copy the geology vector map to a new map called bench_geology_copy.
tools.g_copy(vector="geology,bench_geology_copy")
