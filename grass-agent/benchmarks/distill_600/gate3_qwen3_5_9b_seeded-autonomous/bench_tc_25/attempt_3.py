from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to bench_geology_copy using the correct parameter name 'vector' and 'output'
tools.g_copy(vector="geology", output="bench_geology_copy", overwrite=True)
