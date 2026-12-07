from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation@PERMANENT")

tools.v_rast_stats(map="geology@PERMANENT", layer="1", type="area", raster="elevation@PERMANENT", column_prefix="elev", method="average", flags="c")
