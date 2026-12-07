from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    # Match boundary_state vector polygons, 1000 m cells, snap grid outward to multiples of 1000 m
    tools.g_region(vector="boundary_state", res=1000, flags="a")
    # Cubic (bicubic) interpolation of elevation onto the aligned grid
    tools.r_resamp_interp(
        input="elevation",
        output="distill_state_elev_cubic_1000m_aligned",
        method="bicubic",
    )
    # Standardize to z-score using mean 110.0 and stddev 20.0 (double precision via floating point literals)
    tools.r_mapcalc(
        expression="distill_state_elev_zscore_1000m = (distill_state_elev_cubic_1000m_aligned - 110.0) / 20.0"
    )
