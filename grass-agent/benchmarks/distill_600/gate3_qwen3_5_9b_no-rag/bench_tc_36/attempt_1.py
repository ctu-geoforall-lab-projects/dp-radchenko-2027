from grass.tools import Tools
import grass.script

tools = Tools()

# Create a temporary region context to ensure consistent processing environment
with grass.script.RegionManager():
    # Compute aspect from elevation raster
    tools.r_slope_aspect(elevation='elevation', azimuth='aspect')

    # Define the aspect range for north-facing slopes (315-45 degrees)
    # GRASS r.mapcalc handles arithmetic operations within string expressions
    bench_north_facing = "bench_north_facing"
    
    # Create raster where 1 = north facing (315 <= aspect < 45), 0 = otherwise
    tools.r_mapcalc(expression=f"{bench_north_facing} = (aspect >= 315) + ((aspect < 45) * 1)")
