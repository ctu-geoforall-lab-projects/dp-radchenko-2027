from grass.tools import Tools

tools = Tools()

# Copy the existing geology vector map (geology@PERMANENT) to a new vector map
tools.g_copy(vector="geology,bench_geology_copy")
