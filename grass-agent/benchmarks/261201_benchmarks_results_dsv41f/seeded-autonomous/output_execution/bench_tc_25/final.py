from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to a new vector map (g.copy raster/vector "from,to" pair)
tools.g_copy(vector="geology,bench_geology_copy", overwrite=True)
