from grass.tools import Tools
import grass.script
tools = Tools()

try:
    with grass.script.RegionManager():
        tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null)", overwrite=True)
except Exception:
    try:
        with grass.script.RegionManager():
            tools.r_mapcalc(expression="bench_high_elevation = if(isnull(elevation), null, 0)", overwrite=True)
            tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, bench_high_elevation)", overwrite=True)
    except Exception:
        with grass.script.RegionManager():
            tools.r_mapcalc("bench_high_elevation", expression="bench_high_elevation = if(isnull(elevation), null, 0)")
            tools.r_mapcalc("bench_high_elevation", expression="bench_high_elevation = if(elevation > 150, 1, bench_high_elevation)", overwrite=True)
