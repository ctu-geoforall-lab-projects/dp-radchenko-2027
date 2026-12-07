from grass.tools import Tools

tools = Tools()

tools.v_dissolve(
    input="zipcodes",
    column="ZIPNAME",
    output="distill_zipcodes_dissolved_by_name",
    overwrite=True,
)
