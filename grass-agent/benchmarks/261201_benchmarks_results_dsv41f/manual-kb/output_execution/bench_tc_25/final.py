from grass.tools import Tools

tools = Tools()

# Create a copy of the geology vector map (v.patch combines/copies the input map into a new output map)
tools.v_patch(input="geology", output="bench_geology_copy")
