from grass.tools import Tools

tools = Tools()

# Copy the geology vector to a new map (inputs: geology; outputs: bench_geology_copy)
tools.v_import(input="geology", output="bench_geology_copy", overwrite=True)
