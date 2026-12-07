from grass.tools import Tools
import io

tools = Tools()

# Reclassify soils: 1-10 -> 1, 11-25 -> 2, everything else -> NULL
rules = io.StringIO("1 thru 10 = 1\n11 thru 25 = 2\n* = NULL\nend\n")
tools.r_reclass(
    input="soils",
    output="distill_soils_two_zones",
    rules=rules,
    title="Soils reclassified into two zones",
    overwrite=True,
)

# Convert the reclassified zones into smoothed vector polygons
tools.r_to_vect(
    flags="s",
    input="distill_soils_two_zones",
    output="distill_soils_two_zone_polys",
    type="area",
    overwrite=True,
)

# Add a double-precision area_ha column
tools.v_db_addcolumn(
    map="distill_soils_two_zone_polys",
    columns="area_ha double precision",
)

# Populate area_ha with each polygon's area in hectares
tools.v_to_db(
    map="distill_soils_two_zone_polys",
    option="area",
    columns="area_ha",
    units="hectares",
    overwrite=True,
)
