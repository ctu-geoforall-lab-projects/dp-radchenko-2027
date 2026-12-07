from grass.tools import Tools
tools = Tools()

# streets@PERMANENT is a line layer (49746 lines).
# zipcodes@PERMANENT is an area layer (48 areas, 158 boundaries).
# v.clip dissolves the clip map boundaries by default, so the union of all
# zipcode polygons is used as the clipping boundary.
tools.v_clip(
    input="streets",
    clip="zipcodes",
    output="distill_streets_inside_zips",
    overwrite=True,
)
