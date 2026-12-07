from grass.tools import Tools
tools = Tools()

# Extract geology polygons that have a non-null GEO_NAME into bench_named_geology
tools.v_extract(input="geology", cats=None, where="GEO_NAME IS NOT NULL", output="bench_named_geology", dissolve_column=None, new=-1, type="area", flags=None, overwrite=None, verbose=None, quiet=None, superquiet=None)
