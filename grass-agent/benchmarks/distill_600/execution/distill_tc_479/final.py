from grass.tools import Tools

tools = Tools()

# Dissolve adjacent polygons in the zipcodes vector map that share the
# same ZIPNAME attribute value into unified (multi)polygons.
tools.v_dissolve(
    input="zipcodes",
    layer="1",
    column="ZIPNAME",
    output="distill_zipcodes_merged_by_zipname",
)
