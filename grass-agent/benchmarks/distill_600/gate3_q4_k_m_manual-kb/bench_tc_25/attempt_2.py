from grass.tools import Tools

tools = Tools()

# Copy the geology vector map to a new map called bench_geology_copy.
tools.t_copy(input="geology", output="bench_geology_copy")
