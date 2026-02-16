# Driving Distance Calculator

A Python application that calculates the driving distance and estimated travel time between two addresses using **free OpenStreetMap services**. No API key required!

## Features

- ✅ **100% Free** - No API keys or registration needed
- Calculate driving distance between any two addresses worldwide
- Get estimated travel time
- Uses OpenStreetMap (Nominatim) for geocoding
- Uses OSRM (Open Source Routing Machine) for routing
- Support for command-line arguments or interactive input
- Display results in both miles and kilometers

## Prerequisites

- Python 3.6 or higher
- Internet connection

## Setup

### Install Dependencies

```bash
pip install -r requirements.txt
```

That's it! No API keys or configuration needed.

## Usage

### Interactive Mode

Run the script and enter addresses when prompted:

```bash
python driving_distance.py
```

### Command-Line Mode

Pass addresses as arguments:

```bash
python driving_distance.py "New York, NY" "Boston, MA"
```

### Example Output

```
======================================================================
Driving Distance Calculator (Free - No API Key Required!)
Using OpenStreetMap and OSRM
======================================================================

Calculating route from:
  Start: New York, NY
  End:   Boston, MA

[1/3] Geocoding start address...
  ✓ Found: New York, New York, United States

[2/3] Geocoding destination address...
  ✓ Found: Boston, Suffolk County, Massachusetts, United States

[3/3] Calculating driving route...

======================================================================
ROUTE INFORMATION
======================================================================
From: New York, New York, United States
To:   Boston, Suffolk County, Massachusetts, United States

📏 Distance:
   215.3 miles
   346.5 kilometers
   346,501 meters

⏱️  Estimated Duration:
   3 hours 52 minutes
   (232.4 minutes)
======================================================================

💡 Note: Routes calculated using OpenStreetMap data
```

## How It Works

1. **Geocoding**: Uses Nominatim (OpenStreetMap's geocoding service) to convert addresses into GPS coordinates
2. **Routing**: Uses OSRM public API to calculate the driving route between coordinates
3. **Results**: Displays distance and duration in multiple formats

## Tips for Best Results

- Be specific with addresses (include city, state/province, country)
- Examples of good addresses:
  - "1600 Pennsylvania Avenue NW, Washington, DC"
  - "Times Square, New York, NY"
  - "Eiffel Tower, Paris, France"
  - "London, UK"

## Limitations

- Uses free public servers, so please be respectful:
  - Nominatim: Max 1 request per second
  - OSRM: Public demo server (use for testing/personal projects)
- For production applications with high volume, consider:
  - Running your own OSRM server
  - Using commercial APIs (Google Maps, Mapbox, etc.)

## Troubleshooting

**Error: Could not find address**
- Try being more specific (add city, state, country)
- Check spelling of the address
- Try a nearby landmark instead

**Network/Timeout errors**
- Check your internet connection
- The free public servers may be busy, try again
- Consider adding retry logic for production use

**Slow performance**
- The geocoding service adds a small delay between requests
- This is normal and respectful to the free service

## Technologies Used

- **geopy**: Python geocoding library
- **Nominatim**: OpenStreetMap's geocoding service
- **OSRM**: Open Source Routing Machine for route calculation
- **OpenStreetMap**: Free, community-driven map data

## License

MIT License - feel free to use and modify as needed.

## Credits

This project uses free and open-source services:
- OpenStreetMap contributors
- OSRM Project
- Nominatim service
