from grass.tools import Tools
tools = Tools()

# Get manual card for v.db.join to ensure the correct parameters and constraints
tools.get_manual_card(module_name='v.db.join')

# Get manual card for r.stats to ensure the correct parameters and constraints
tools.get_manual_card(module_name='r.stats')

# Get manual card for v.out.ogr to ensure the correct parameters and constraints
tools.get_manual_card(module_name='v.out.ogr')

# Perform the task in steps
with grass.script.RegionManager():
    # Interpolate elevation points to the boundaries of the geology polygons
    tools.v_interpolate(
        input='elev_points',
        output='elev_points_interpolated',
        column='elevation',
        method='nearest',
        resolution='100'
    )

    # Join the interpolated elevation data to the geology polygons
    tools.v_db_join(
        map='geology',
        column='cat',
        other_table='elev_points_interpolated',
        other_column='cat',
        column_prefix='elev_'
    )

    # Calculate the mean elevation for each geology polygon
    tools.r_stats(
        input='elevation',
        raster='geology',
        output='bench_geology_elevation',
        method='mean'
    )

    # Export the result to a shapefile
    tools.v_out_ogr(
        input='geology',
        output='bench_geology_elevation.shp',
        format='ESRI Shapefile'
    )
