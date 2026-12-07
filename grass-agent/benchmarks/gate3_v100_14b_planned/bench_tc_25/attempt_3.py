from grass.tools import Tools
tools = Tools()

# Copy the geology vector to a new vector map
tools.v_import(input="geology", output="bench_geology_copy", flags=["o"])
