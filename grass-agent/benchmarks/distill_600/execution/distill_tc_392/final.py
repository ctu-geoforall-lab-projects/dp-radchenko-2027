from grass.tools import Tools
import grass.script

tools = Tools()

# Make sure outputs from any previous run are removed so that no stale
# attribute columns (e.g. len_km) survive, which is what caused
# "Column <len_km> exists" on the previous run.
for out_map in ("distill_roadsmajor_sinuosity_calc", "distill_roadsmajor_curvy_lines"):
    with grass.script.RegionManager():
        try:
            tools.g_remove(name=out_map, type="vector", flags="f", quiet=True)
        except Exception:
            pass

# Copy the major roads lines
tools.v_extract(
    input="roadsmajor",
    output="distill_roadsmajor_sinuosity_calc",
    type="line",
    overwrite=True,
)

# Add the two double precision attribute columns
tools.v_db_addcolumn(
    map="distill_roadsmajor_sinuosity_calc",
    columns="len_km double precision,sinuosity_val double precision",
)

# Populate length in kilometers
tools.v_to_db(
    map="distill_roadsmajor_sinuosity_calc",
    type="line",
    option="length",
    columns="len_km",
    units="kilometers",
    overwrite=True,
)

# Populate sinuosity
tools.v_to_db(
    map="distill_roadsmajor_sinuosity_calc",
    type="line",
    option="sinuous",
    columns="sinuosity_val",
    overwrite=True,
)

# Extract only the curvy lines (sinuosity strictly greater than 1.05)
tools.v_extract(
    input="distill_roadsmajor_sinuosity_calc",
    output="distill_roadsmajor_curvy_lines",
    type="line",
    where="sinuosity_val > 1.05",
    overwrite=True,
)
