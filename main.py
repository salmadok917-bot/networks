import subprocess
import re
import socket
import ipaddress
import os
import shutil
from geolocation.geolocate import get_ip_location



from visualization.geographical_map import create_geographical_map
# ==========================================
# NETWORK PATH VISUALIZER
# ==========================================
def validate_destination(destination):
    try:
        socket.gethostbyname(destination)
        return True

    except socket.gaierror:
        print("\nERROR: Destination does not exist or cannot be resolved.")
        print(f"Invalid destination: {destination}")
        print("Please enter a valid domain name or IP address.")
        return False

destination ="158.255.215.250"
if not validate_destination(destination):
    exit()

MAX_HOPS = 30
TIMEOUT = 1000

print("=" * 50)
print("          NETWORK PATH VISUALIZER")
print("=" * 50)

print(f"\nTracing route to {destination}...\n")

# Find Windows traceroute executable
tracert_path = shutil.which("tracert.exe")

if tracert_path is None:
    tracert_path = os.path.join(
        os.environ.get("SystemRoot", r"C:\Windows"),
        "System32",
        "tracert.exe"
    )

# Check that traceroute exists
if not os.path.isfile(tracert_path):
    print("ERROR: Windows tracert.exe was not found.")
    raise SystemExit(1)

# Run Windows traceroute
try:
    result = subprocess.run(
        [
            tracert_path,
            "-4",
            "-d",
            "-h", str(MAX_HOPS),
            "-w", str(TIMEOUT),
            destination
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="mbcs",
        errors="replace",
        timeout=90
    )

except subprocess.TimeoutExpired:
    print("ERROR: Traceroute took too long.")
    raise SystemExit(1)

except OSError as error:
    print("ERROR running traceroute:", error)
    raise SystemExit(1)

# Display command output for troubleshooting
print("Traceroute command finished.")
print("Return code:", result.returncode)


# Store discovered hops and latency
hops = []
latencies = {}

# Read traceroute output line by line
for line in result.stdout.splitlines():

    # Identify hop number
    match = re.match(r"^\s*(\d+)\s+(.*)$", line)

    if not match:
        continue

    hop_number = int(match.group(1))
    hop_content = match.group(2)

    # Extract response times in milliseconds
    time_values = re.findall(
        r"(<\s*\d+|\d+)\s*ms",
        hop_content,
        re.IGNORECASE
    )

    times = [
        int(value.replace("<", "").strip())
        for value in time_values
    ]

    # Calculate average latency
    if times:
        latencies[hop_number] = round(
            sum(times) / len(times), 2
        )
    else:
        latencies[hop_number] = None

    # Extract IPv4 addresses
    candidates = re.findall(
        r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])",
        hop_content
    )

    for candidate in candidates:

        try:
            address = ipaddress.ip_address(candidate)

            if address.version == 4:
                hops.append((hop_number, str(address)))
                break


        except ValueError:
            continue

# Display discovered hops
print("\n" + "=" * 50)
print("             DISCOVERED NETWORK HOPS")
print("=" * 50)



    
if hops:

    for hop_number, ip in hops:

        address = ipaddress.ip_address(ip)

        if address.is_global:
            location_type = "Public IP"
        else:
            location_type = "Private / Non-global IP"

        latency = latencies.get(hop_number)

        if latency is not None:
            latency_text = f"{latency} ms"
        else:
            latency_text = "No response"

        print(
            f"Hop {hop_number}: "
            f"{ip} - {location_type} "
            f"| Latency: {latency_text}"
        )

    print("\nTotal discovered hops:", len(hops))



else:
    print("No responding hops with IP addresses were found.")
    print("\nRaw traceroute output:")
    print(result.stdout)

print("\nTraceroute completed!")
print("=" * 50)
# ==========================================
# GEO-IP LOOKUP
# ==========================================

geo_locations = {}

print("\nStarting Geo-IP lookup...")

for hop_number, ip in hops:

    address = ipaddress.ip_address(ip)

    if address.is_global:

        print(f"\nGetting location for {ip}...")

        location = get_ip_location(ip)

        geo_locations[hop_number] = location

        if location:
            print(f"Country: {location['country']}")
            print(f"City: {location['city']}")
            print(f"Latitude: {location['latitude']}")
            print(f"Longitude: {location['longitude']}")

        else:
            print("Location not available.") 
# NETWORK PATH VISUALIZATION
# ==========================================
# ==========================================
# CREATE GEOGRAPHICAL MAP
# ==========================================

create_geographical_map(geo_locations, destination)
from visualization.network_graph import show_network_graph


show_network_graph(hops, destination, latencies)
# ==========================================
# ==========================================
# SAVE RESULTS TO JSON
# ==========================================

import json

results = {
    "destination": destination,
    "total_hops": len(hops),
    "hops": [
        {
    "hop_number": hop_number,
    "ip": ip,
    "latency_ms": latencies.get(hop_number),
    "location": geo_locations.get(hop_number)
}
        for hop_number, ip in hops
    ]
}

results_folder = "results"
os.makedirs(results_folder, exist_ok=True)

json_file = os.path.join(
    results_folder,
    "network_path.json"
)

with open(json_file, "w") as file:
    json.dump(results, file, indent=4)

print(f"\nJSON results saved successfully: {json_file}")

