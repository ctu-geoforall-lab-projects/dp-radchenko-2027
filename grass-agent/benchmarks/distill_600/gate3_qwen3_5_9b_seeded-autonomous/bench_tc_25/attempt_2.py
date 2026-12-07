from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to bench_geology_copy
tools.g_copy(vector="geology", output="bench_geology_copy")
