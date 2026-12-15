# Network Path Visualizer

## Project Description
A Python application that traces the network route to a destination website, identifies responding routers, measures latency, retrieves approximate geographical locations of public IP addresses, and visualizes the network path.

## Features
- Traceroute using Windows tracert.
- IPv4 address extraction.
- Public and private IP classification.
- Network latency measurement.
- Geo-IP location lookup.
- Network graph visualization.
- Interactive geographical map.
- JSON results export.

## Technologies Used
- Python
- Requests
- Folium
- NetworkX
- Matplotlib
- IPWho.is API

## Project Structure
- `main.py` – Main application.
- `geolocation/` – IP geolocation functionality.
- `visualization/` – Network graph and geographical map.
- `results/` – Generated maps, graphs, and JSON data.

## How to Run
1. Install Python.
2. Install dependencies:

   `pip install requests folium networkx matplotlib`

3. Run the application:

   `python main.py`

## Output Files
- `network_path.png` – Network graph.
- `network_path.html` – Interactive geographical map.
- `network_path.json` – Saved network results.

## Notes
Geographical locations are approximate and depend on the Geo-IP service. Some routers may not respond to traceroute requests.