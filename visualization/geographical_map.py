
import os
import folium
from folium.plugins import MarkerCluster


def create_geographical_map(geo_locations, destination):

    # Keep only hops with valid geographical coordinates
    valid_locations = []

    for hop_number, location in geo_locations.items():

        if not location:
            continue

        latitude = location.get("latitude")
        longitude = location.get("longitude")

        if latitude is None or longitude is None:
            continue

        valid_locations.append({
            "hop_number": hop_number,
            "ip": location["ip"],
            "country": location["country"],
            "city": location["city"],
            "latitude": float(latitude),
            "longitude": float(longitude)
        })

    if not valid_locations:
        print("No geographical locations available for the map.")
        return

    # Calculate map center
    center_lat = sum(
        item["latitude"] for item in valid_locations
    ) / len(valid_locations)

    center_lon = sum(
        item["longitude"] for item in valid_locations
    ) / len(valid_locations)

    # Create map
    network_map = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=3,
        tiles="Esri.WorldStreetMap"
    )

    # Group nearby markers
    marker_cluster = MarkerCluster().add_to(network_map)

    route_coordinates = []

    # Add a marker for every located hop
    for item in valid_locations:

        popup_text = (
            f"Hop: {item['hop_number']}<br>"
            f"IP: {item['ip']}<br>"
            f"Country: {item['country']}<br>"
            f"City: {item['city']}<br>"
            f"Latitude: {item['latitude']}<br>"
            f"Longitude: {item['longitude']}"
        )

        folium.Marker(
            location=[
                item["latitude"],
                item["longitude"]
            ],
            popup=folium.Popup(popup_text, max_width=300),
            tooltip=f"Hop {item['hop_number']} - {item['ip']}",
            icon=folium.Icon(color="blue", icon="globe")
        ).add_to(marker_cluster)

        route_coordinates.append([
            item["latitude"],
            item["longitude"]
        ])

    # Connect geographical hops
    if len(route_coordinates) >= 2:

        folium.PolyLine(
            locations=route_coordinates,
            color="blue",
            weight=4,
            opacity=0.8,
            tooltip="Network route"
        ).add_to(network_map)

        network_map.fit_bounds(route_coordinates)

    # Save HTML map
    results_folder = "results"
    os.makedirs(results_folder, exist_ok=True)

    map_file = os.path.join(
        results_folder,
        "network_path.html"
    )

    network_map.save(map_file)

    print(f"Geographical map saved successfully: {map_file}")
