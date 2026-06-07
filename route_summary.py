def generate_route_summary(
        source,
        destination,
        path,
        distance):

    summary = f"""
====================================
INTELLIGENT ROUTE SUMMARY
====================================

Source      : {source}
Destination : {destination}

Shortest Path:
{" -> ".join(path)}

Total Distance:
{distance} km

Status:
Route Optimized Successfully

====================================
"""

    return summary