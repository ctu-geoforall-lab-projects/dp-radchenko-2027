from grass.tools import Tools
tools = Tools()

# Copy the geology vector to the new vector map bench_geology_copy
tools.v_extract(input="geology", output="bench_geology_copy")
