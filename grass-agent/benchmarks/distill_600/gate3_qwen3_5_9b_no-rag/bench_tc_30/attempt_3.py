from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    output = "bench_named_geology"
    expression = f"""map={output} type=vector flags=u input=geology column=GEO_NAME using=vect"""
    tools.v_in_lump(expression=expression)
