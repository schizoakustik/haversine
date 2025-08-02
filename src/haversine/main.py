from math import pi, sqrt, sin, cos, atan2, radians
from dataclasses import dataclass

@dataclass
class Point:
    lat: float
    lon: float

malmö = Point(55.6, 13.0)
göteborg = Point(57.7, 12.0)
london = Point(51.5, -0.1)
rom = Point(41.8849, 12.4983)
bodö = Point(67.286, 14.381)
tromsö = Point(69.655, 18.924)


def calculate_distance(pos1: Point, pos2: Point) -> float:
    R = 6367 # Mean radius of earth in km
    lat1 = pos1.lat
    lon1 = pos1.lon
    lat2 = pos2.lat
    lon2 = pos2.lon

    dist_lat = radians(lat2-lat1)
    dist_lon = radians(lon2-lon1)

    a = pow(sin(dist_lat / 2), 2) + cos(radians(lat1)) * cos(radians(lat2)) * pow(sin(dist_lon / 2), 2)
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c


if __name__ == '__main__':
    print(f'Det är {calculate_distance(malmö, rom):.2f} km mellan Malmö och Rom.')
    print(f'Det är {calculate_distance(malmö, bodö):.2f} km mellan Malmö och Bodö.')
    print(f'Det är {calculate_distance(malmö, tromsö):.2f} km mellan Malmö och Tromsö.')