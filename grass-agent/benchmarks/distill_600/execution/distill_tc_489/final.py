from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="zipcodes", res="25", flags="a")
    tools.r_resamp_interp(input="elevation", output="distill_zip_elev_bilin_25m_snapped", method="bilinear")
    stats = tools.r_univar(map="distill_zip_elev_bilin_25m_snapped", format="shell").stdout
    min_val = None
    max_val = None
    for line in stats.strip().splitlines():
        if line.startswith("min="):
            min_val = float(line.split("=", 1)[1])
        elif line.startswith("max="):
            max_val = float(line.split("=", 1)[1])
    tools.r_mapcalc(expression=f"distill_zip_elev_norm01_25m = (distill_zip_elev_bilin_25m_snapped - ({min_val})) / (({max_val}) - ({min_val}))")
