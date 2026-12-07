from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(purpose="map", mapset="PERMANENT")
    result_raster = tools.r_mapcalc(expression="bench_elevation_below_200 = if(elevation <= 200, elevation, null)")
