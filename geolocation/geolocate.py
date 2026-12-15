


import requests
import ipaddress


def get_ip_location(ip):

    try:
        address = ipaddress.ip_address(ip)

        if not address.is_global:
            print(f"Skipping private IP: {ip}")
            return None

        url = f"https://ipwho.is/{ip}"

        response = requests.get(url, timeout=20)
        response.raise_for_status()

        data = response.json()

        if data.get("success") is not True:
            print("API Error:", data.get("message"))
            return None

        location = {
            "ip": ip,
            "country": data.get("country"),
            "city": data.get("city"),
            "latitude": data.get("latitude"),
            "longitude": data.get("longitude")
        }

        return location

    except (ValueError, requests.RequestException) as error:
        print(f"Error: {error}")
        return None


if __name__ == "__main__":

    print("Testing Geo-IP service...\n")

    result = get_ip_location("8.8.8.8")

    if result:
        print("\nSUCCESS! LOCATION FOUND")
        print("-" * 35)

        for key, value in result.items():
            print(f"{key}: {value}")
    else:
        print("\nLocation lookup failed.")
