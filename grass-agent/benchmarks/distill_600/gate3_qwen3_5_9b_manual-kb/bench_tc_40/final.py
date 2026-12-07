from grass.tools import Tools
tools = Tools()

raster_input = 'lakes'
output_rast = 'bench_lake_clumps'
output_vect = 'bench_lake_clump_polygons'

tools.r_clump(input=raster_input, output=output_rast)
tools.r_to_vect(input=output_rast, output=output_vect, type='area')
