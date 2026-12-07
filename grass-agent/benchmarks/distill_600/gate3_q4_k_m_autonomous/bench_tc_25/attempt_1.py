from grass.tools import Tools

tools = Tools()

# Copy the existing geology vector map to a new copy called bench_geology_copy.
# The input map is available as "geology" in the dataset.
tools.g_copy(vector="geology,bench_geology_copy")
