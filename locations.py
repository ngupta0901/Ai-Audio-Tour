"""
Utility module for location-based operations and nearby places discovery
"""

import os
import requests
from typing import Optional, List, Dict
from dataclasses import dataclass
from math import radians, cos, sin, asin, sqrt


@dataclass
class Location:
    """Represents a geographic location"""
    name: str
    latitude: float
    longitude: float
    address: str
    category: str  # History, Architecture, Culinary, Culture
    distance_m: float = 0.0
    place_id: Optional[str] = None
    rating: Optional[float] = None
    website: Optional[str] = None


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees)
    Returns distance in meters
    """
    # convert decimal degrees to radians
    lat1_rad, lon1_rad, lat2_rad, lon2_rad = map(radians, [lat1, lon1, lat2, lon2])
    
    # haversine formula
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    a = sin(dlat / 2) ** 2 + cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    r = 6371000  # Radius of earth in meters
    return c * r


def get_nearby_places(
    latitude: float,
    longitude: float,
    interests: List[str],
    radius_m: float = 200.0,
    api_key: Optional[str] = None
) -> List[Location]:
    """
    Find nearby places based on user interests and location.
    
    Args:
        latitude: User's latitude
        longitude: User's longitude
        interests: List of interests (History, Architecture, Culinary, Culture)
        radius_m: Search radius in meters (default 200m)
        api_key: Google Places API key
    
    Returns:
        List of nearby Location objects
    """
    
    if not api_key:
        api_key = os.getenv("GOOGLE_PLACES_API_KEY")

    
    if not api_key:
        # Return mock data for testing if API key not available
        return _get_mock_places(latitude, longitude, interests, radius_m)
    
    nearby_places = []
    
    # Map interest categories to Google Places types
    place_type_mapping = {
        "History": [
            "museum",
            "tourist_attraction"
        ],
        "Architecture": [
            "tourist_attraction"
        ],
        "Culinary": [
            "restaurant",
            "bakery",
            "cafe",
            "food"
        ],
        "Culture": [
            "museum",
            "art_gallery",
            "tourist_attraction"
        ]
    }
    
    # Search for each interest category
    for interest in interests:
        place_types = place_type_mapping.get(interest, [interest.lower()])
        
        for place_type in place_types:
            try:
                nearby_places.extend(
                    _search_google_places(
                        latitude,
                        longitude,
                        place_type,
                        radius_m,
                        api_key,
                        interest
                    )
                )
            except Exception as e:
                print(f"Error searching for {place_type}: {e}")
    
    # Remove duplicates and sort by distance
    unique_places = {}
    for place in nearby_places:
        if place.name not in unique_places:
            unique_places[place.name] = place
    
    sorted_places = sorted(
        [p for p in unique_places.values() if p.rating is None or p.rating > 4.5],
        key=lambda x: x.distance_m
    )
    
    return sorted_places[:15]  # Return top 15


def _search_google_places(
    latitude: float,
    longitude: float,
    place_type: str,
    radius_m: float,
    api_key: str,
    category: str
) -> List[Location]:
    """Search Google Places API for nearby locations"""
    
    try:
        url = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
        params = {
            "location": f"{latitude},{longitude}",
            "radius": radius_m,
            "type": place_type,
            "key": api_key
        }
        
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        
        locations = []
        
        if data.get("results"):
            for result in data["results"]:
                distance = haversine_distance(
                    latitude,
                    longitude,
                    result["geometry"]["location"]["lat"],
                    result["geometry"]["location"]["lng"]
                )
                
                if distance <= radius_m:
                    location = Location(
                        name=result.get("name", "Unknown"),
                        latitude=result["geometry"]["location"]["lat"],
                        longitude=result["geometry"]["location"]["lng"],
                        address=result.get("vicinity", ""),
                        category=category,
                        distance_m=distance,
                        place_id=result.get("place_id"),
                        rating=result.get("rating")
                    )
                    locations.append(location)
        
        return locations
    
    except Exception as e:
        print(f"Error in Google Places search: {e}")
        return []


def _get_mock_places(
    latitude: float,
    longitude: float,
    interests: List[str],
    radius_m: float
) -> List[Location]:
    """
    Return mock nearby places for testing/demo purposes
    """
    
    mock_data = {
        "History": [
            Location(
                name="Historic Downtown Museum",
                latitude=latitude + 0.001,
                longitude=longitude + 0.0005,
                address="123 Main Street",
                category="History",
                distance_m=80.0,
                rating=4.5
            ),
            Location(
                name="Old City Hall",
                latitude=latitude - 0.0008,
                longitude=longitude + 0.0012,
                address="456 Center Ave",
                category="History",
                distance_m=140.0,
                rating=4.2
            ),
        ],
        "Architecture": [
            Location(
                name="Art Deco Building",
                latitude=latitude + 0.0007,
                longitude=longitude - 0.0008,
                address="789 Design Lane",
                category="Architecture",
                distance_m=95.0,
                rating=4.6
            ),
            Location(
                name="Modern Library",
                latitude=latitude - 0.0006,
                longitude=longitude - 0.0010,
                address="321 Education Blvd",
                category="Architecture",
                distance_m=155.0,
                rating=4.7
            ),
        ],
        "Culinary": [
            Location(
                name="Heritage Restaurant",
                latitude=latitude + 0.0005,
                longitude=longitude + 0.0008,
                address="555 Flavor Street",
                category="Culinary",
                distance_m=85.0,
                rating=4.4
            ),
            Location(
                name="Local Market & Café",
                latitude=latitude - 0.0009,
                longitude=longitude + 0.0006,
                address="222 Market Square",
                category="Culinary",
                distance_m=130.0,
                rating=4.3
            ),
        ],
        "Culture": [
            Location(
                name="Art Gallery & Museum",
                latitude=latitude + 0.0009,
                longitude=longitude - 0.0005,
                address="888 Culture Court",
                category="Culture",
                distance_m=120.0,
                rating=4.8
            ),
            Location(
                name="Cultural Center",
                latitude=latitude - 0.0007,
                longitude=longitude - 0.0009,
                address="333 Arts Avenue",
                category="Culture",
                distance_m=165.0,
                rating=4.5
            ),
        ]
    }
    
    all_places = []
    for interest in interests:
        all_places.extend(mock_data.get(interest, []))
    
    # Sort by distance and filter within radius
    sorted_places = sorted(
        [p for p in all_places if p.distance_m <= radius_m],
        key=lambda x: x.distance_m
    )
    
    return sorted_places


def format_location_for_display(location: Location) -> str:
    """Format location for display in UI"""
    distance_str = f"{location.distance_m:.0f}m away"
    rating_str = f"⭐ {location.rating}" if location.rating else "No rating"
    return f"{location.name} ({location.category}) - {distance_str} - {rating_str}"


def get_map_embed_url(latitude: float, longitude: float, zoom: int = 16) -> str:
    """Generate Google Maps embed URL for a location"""
    api_key = os.getenv("GOOGLE_MAPS_API_KEY", "")
    if not api_key:
        # Return a generic maps URL without API key
        return f"https://maps.google.com/maps?q={latitude},{longitude}&z={zoom}&output=embed"
    return f"https://www.google.com/maps/embed/v1/place?q={latitude},{longitude}&zoom={zoom}&key={api_key}"
