from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(map="boundary_state")
schools_v = tools.v_inpahtoto(input="schools.shp", output="bench_schools", f="ESRI Shapefile")
tools.v_buffer(elevation=schools_v, distance=500, output="bench_school_buffers", overwrite=True)
