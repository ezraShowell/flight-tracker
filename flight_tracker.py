from FlightRadar24 import FlightRadar24API
import time

fr = FlightRadar24API()
APPROACH_RADIUS = 2414 #1.5 mi
RUNWAY_START_LAT = 39.650709
RUNWAY_START_LONG = -79.918772
MILITARY_TYPES = {"C17", "K35R", "KC10", "C30J", "C130", "E6", "P8", "R135", "H47", "F16", "F18", "F35", "B52", "HAWK", "H64"}
SEARCH_INTERVAL = 15 # Seconds


# Squared euclidean distance 
def distance(lat1, lon1, lat2, lon2):
    return (lat1 - lat2)**2 + (lon1 - lon2)**2

print("FLIGHTRADAR24 FLIGHT TRACKER")
print("------------------------------------------")

# Morgantown Municipal Airport radius 3.5 mi,
bounds = fr.get_bounds_by_point(39.672368, -79.922235, APPROACH_RADIUS)

while True:
    print("Looking for flights on approach...")
    flights = fr.get_flights(bounds=bounds) # get list of flights

    # Filter out flights above 5,000 feet
    flights = [f for f in flights if f.altitude <= 5000 and f.altitude > 30]

    # If there are no flights in the area, print a message and wait for 10 seconds before checking again
    if not flights:
        print("There are no flights on approach.")
        print("-------------------------------------------------")
        time.sleep(SEARCH_INTERVAL)
        continue
    
    # Select closest flight to start of the runway
    closest_flight = min(flights, key=lambda f: distance(f.latitude, f.longitude, RUNWAY_START_LAT, RUNWAY_START_LONG))
    is_military = closest_flight.aircraft_code in MILITARY_TYPES


    details = fr.get_flight_details(closest_flight)
    model = details.get("aircraft", {}).get("model", {}).get("text", "Unknown")
    print("Model: " + model)

    if(is_military):
        print("Class: Military")
    else:
        print("Class: Civilian")

    print("Speed: " + str(closest_flight.ground_speed) + " knots")
    print("Altitude: " + str(closest_flight.altitude) + " ft")
    print("Heading: " + str(closest_flight.heading) + "°")
    print("Callsign: " + closest_flight.callsign) 
    print("Origin: " + closest_flight.origin_airport_iata)
    print("-------------------------------------------------")

    time.sleep(SEARCH_INTERVAL)




