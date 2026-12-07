from grass.tools import Tools
import grass.script
tools = Tools()
v_import_input="schools.shp"
v_import_output="schools"
tools.v_import(input=v_import_input, layer=None, output=v_import_output)
with grass.script.RegionManager():
    tools.g_region(raster=v_import_output, res="500", align=True)
    tools.v_buffer(input=v_import_output, output="bench_school_buffers", distance=500, overwrite=True)
