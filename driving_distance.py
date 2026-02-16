#!/usr/bin/env python3
"""
Driving Distance Calculator
Calculates the driving distance between two addresses using free OpenStreetMap services
No API key required!
"""

import sys
import re
import requests
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderServiceError


def clean_address_variations(address):
    """
    Generate address variations for geocoding fallback

    Args:
        address (str): Original address

    Returns:
        list: List of address variations to try
    """
    variations = [address]  # Always try original first

    # Remove suite/apartment/unit numbers
    # Patterns like: #10, # 10, Suite 10, Apt 5, Unit 10, Ste 10, Apt. 5, etc.
    patterns = [
        r'\s*#\s*\d+\w*',  # #10, # 10
        r'\s*,?\s*(?:Suite|Ste|Apt|Apartment|Unit|Rm|Room)\.?\s+[#]?\w+',  # Suite 10, Apt. 5, etc.
        r'\s*,?\s*(?:Building|Bldg)\.?\s+\w+',  # Building A, Bldg. B
    ]

    cleaned = address
    for pattern in patterns:
        cleaned = re.sub(pattern, '', cleaned, flags=re.IGNORECASE)

    # Clean up any double commas or extra spaces
    cleaned = re.sub(r'\s*,\s*,\s*', ', ', cleaned)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()

    if cleaned != address and cleaned:
        variations.append(cleaned)

    # Try without ZIP code as last resort (keep street, city, state)
    # Match 5-digit or 5+4 digit ZIP codes
    no_zip = re.sub(r'\s*,?\s*\d{5}(-\d{4})?\s*$', '', cleaned).strip()
    if no_zip != cleaned and no_zip:
        variations.append(no_zip)

    return variations


def geocode_address(address, geolocator):
    """
    Convert an address to coordinates using Nominatim (OpenStreetMap)
    Tries multiple address variations for better tolerance

    Args:
        address (str): Address to geocode
        geolocator: Nominatim geolocator instance

    Returns:
        tuple: (latitude, longitude, formatted_address) or None if not found
    """
    variations = clean_address_variations(address)

    for i, variation in enumerate(variations):
        try:
            location = geolocator.geocode(variation, timeout=10)
            if location:
                if i > 0:
                    print(f"  (Using simplified address: {variation})")
                return (location.latitude, location.longitude, location.address)
        except (GeocoderTimedOut, GeocoderServiceError) as e:
            if i == len(variations) - 1:  # Only show error on last attempt
                print(f"  Geocoding error: {str(e)}")
            continue

    return None


def get_driving_route(start_coords, end_coords):
    """
    Get driving route using OSRM (Open Source Routing Machine)

    Args:
        start_coords (tuple): (latitude, longitude) of start
        end_coords (tuple): (latitude, longitude) of end

    Returns:
        dict: Distance and duration information
    """
    try:
        # OSRM API endpoint (free public server)
        url = f"http://router.project-osrm.org/route/v1/driving/{start_coords[1]},{start_coords[0]};{end_coords[1]},{end_coords[0]}"

        params = {
            'overview': 'false',
            'steps': 'false'
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data['code'] != 'Ok':
            return {"error": f"Routing error: {data.get('message', 'Unknown error')}"}

        route = data['routes'][0]
        distance_meters = route['distance']
        duration_seconds = route['duration']

        # Convert to human-readable format
        distance_km = distance_meters / 1000
        distance_miles = distance_km * 0.621371
        duration_minutes = duration_seconds / 60
        duration_hours = duration_minutes / 60

        return {
            "distance_meters": distance_meters,
            "distance_km": round(distance_km, 2),
            "distance_miles": round(distance_miles, 2),
            "duration_seconds": duration_seconds,
            "duration_minutes": round(duration_minutes, 1),
            "duration_hours": round(duration_hours, 2)
        }

    except requests.exceptions.RequestException as e:
        return {"error": f"Network error: {str(e)}"}
    except Exception as e:
        return {"error": f"Error: {str(e)}"}


def format_duration(minutes):
    """Format duration in a readable way"""
    hours = int(minutes // 60)
    mins = int(minutes % 60)

    if hours > 0:
        return f"{hours} hour{'s' if hours != 1 else ''} {mins} minute{'s' if mins != 1 else ''}"
    else:
        return f"{mins} minute{'s' if mins != 1 else ''}"


def main():
    """Main function to run the driving distance calculator"""

    print("=" * 70)
    print("Driving Distance Calculator (Free - No API Key Required!)")
    print("Using OpenStreetMap and OSRM")
    print("=" * 70)

    # Initialize geocoder
    geolocator = Nominatim(user_agent="driving_distance_calculator")

    # Get addresses from user
    if len(sys.argv) == 3:
        start_address = sys.argv[1]
        end_address = sys.argv[2]
    else:
        start_address = input("\nEnter starting address: ").strip()
        end_address = input("Enter destination address: ").strip()

    if not start_address or not end_address:
        print("Error: Both addresses are required!")
        sys.exit(1)

    print(f"\nCalculating route from:")
    print(f"  Start: {start_address}")
    print(f"  End:   {end_address}")

    # Geocode start address
    print("\n[1/3] Geocoding start address...")
    start_location = geocode_address(start_address, geolocator)

    if not start_location:
        print(f"Error: Could not find starting address '{start_address}'")
        print("Try being more specific (e.g., include city, state, country)")
        sys.exit(1)

    print(f"  [OK] Found: {start_location[2]}")

    # Geocode end address
    print("\n[2/3] Geocoding destination address...")
    end_location = geocode_address(end_address, geolocator)

    if not end_location:
        print(f"Error: Could not find destination address '{end_address}'")
        print("Try being more specific (e.g., include city, state, country)")
        sys.exit(1)

    print(f"  [OK] Found: {end_location[2]}")

    # Calculate route
    print("\n[3/3] Calculating driving route...")
    result = get_driving_route(
        (start_location[0], start_location[1]),
        (end_location[0], end_location[1])
    )

    # Display results
    if "error" in result:
        print(f"\n[ERROR] {result['error']}")
        sys.exit(1)

    print("\n" + "=" * 70)
    print("ROUTE INFORMATION")
    print("=" * 70)
    print(f"From: {start_location[2]}")
    print(f"To:   {end_location[2]}")
    print(f"\nDistance:")
    print(f"   {result['distance_miles']} miles")
    print(f"   {result['distance_km']} kilometers")
    print(f"   {result['distance_meters']:,} meters")
    print(f"\nEstimated Duration:")
    print(f"   {format_duration(result['duration_minutes'])}")
    print(f"   ({result['duration_minutes']} minutes)")
    print("=" * 70)
    print("\nNote: Routes calculated using OpenStreetMap data")


if __name__ == "__main__":
    main()
