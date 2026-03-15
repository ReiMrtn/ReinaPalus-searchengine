# Data 15 tempat di Sydney
sydney_locations = {
    "sydney": {
        "name": "Sydney - Harbour City",
        "category": "city",
        "description": "Kota terbesar di Australia dan ibu kota negara bagian New South Wales. Dikenal dengan Sydney Opera House, Harbour Bridge, dan pantai Bondi.",
        "neighbors": ["parramatta", "manly", "bondi_beach", "sydney_airport", "opera_house", "harbour_bridge", "darling_harbour", "circular_quay", "the_rocks", "newtown", "chinatown", "university_sydney", "taronga_zoo", "blue_mountains"],
        
        "area": "12,368 km²",
        "population": "5,312,000 jiwa (2024)",
        "nicknames": "Harbour City, Emerald City",
        "industries": "Keuangan, Pariwisata, Teknologi",
        "landmarks": "Sydney Opera House, Harbour Bridge",
        "climate": "Subtropis lembap",
        "timezone": "AEST / AEDT",
        "universities": "University of Sydney, UNSW",
        "coordinates": "33.8688° S, 151.2093° E",
        "food": "Seafood, Meat Pie",
        "transportation": "Metro, Ferry, Bus"
    },

    "parramatta": {
        "name": "Parramatta",
        "category": "city",
        "description": "Kota satelit di barat Sydney dan pusat bisnis kedua di NSW.",
        "neighbors": ["sydney"],
        "population": "256,729 jiwa",
        "area": "84 km²",
        "industries": "Bisnis, Administrasi"
    },

    "manly": {
        "name": "Manly",
        "category": "tourist_area",
        "description": "Area wisata terkenal dengan pantai dan jalur ferry dari Sydney.",
        "neighbors": ["sydney"],
        "food": "Seafood, Fish & Chips"
    },

    "bondi_beach": {
        "name": "Bondi Beach",
        "category": "beach",
        "description": "Pantai paling terkenal di Sydney dan tujuan wisata utama.",
        "neighbors": ["sydney"],
        "length": "1 km"
    },

    "sydney_airport": {
        "name": "Sydney Kingsford Smith Airport",
        "category": "airport",
        "description": "Bandara internasional utama Sydney.",
        "neighbors": ["sydney"],
        "code": "SYD",
        "passengers": "44+ juta/tahun"
    },

    "opera_house": {
        "name": "Sydney Opera House",
        "category": "landmark",
        "description": "Gedung pertunjukan ikonik berbentuk layar kapal.",
        "neighbors": ["sydney", "circular_quay"],
        "height": "65 meter"
    },

    "harbour_bridge": {
        "name": "Sydney Harbour Bridge",
        "category": "landmark",
        "description": "Jembatan baja besar yang menghubungkan pusat Sydney dan North Shore.",
        "neighbors": ["sydney"],
        "length": "1,149 meter"
    },

    "darling_harbour": {
        "name": "Darling Harbour",
        "category": "tourist_area",
        "description": "Kawasan wisata dengan museum, restoran, dan akuarium.",
        "neighbors": ["sydney"]
    },

    "circular_quay": {
        "name": "Circular Quay",
        "category": "harbour",
        "description": "Pelabuhan utama dengan ferry menuju berbagai area Sydney.",
        "neighbors": ["sydney", "opera_house"]
    },

    "the_rocks": {
        "name": "The Rocks",
        "category": "historic_area",
        "description": "Kawasan bersejarah dekat Harbour Bridge dengan pasar dan museum.",
        "neighbors": ["sydney"]
    },

    "newtown": {
        "name": "Newtown",
        "category": "neighborhood",
        "description": "Area budaya dengan seni jalanan dan restoran unik.",
        "neighbors": ["sydney"]
    },

    "chinatown": {
        "name": "Sydney Chinatown",
        "category": "district",
        "description": "Kawasan budaya dengan restoran Asia dan pasar malam.",
        "neighbors": ["sydney"]
    },

    "university_sydney": {
        "name": "University of Sydney",
        "category": "university",
        "description": "Universitas tertua di Australia, didirikan tahun 1850.",
        "neighbors": ["sydney"]
    },

    "taronga_zoo": {
        "name": "Taronga Zoo",
        "category": "zoo",
        "description": "Kebun binatang terkenal dengan pemandangan Sydney Harbour.",
        "neighbors": ["sydney"]
    },

    "blue_mountains": {
        "name": "Blue Mountains",
        "category": "national_park",
        "description": "Taman nasional terkenal dekat Sydney dengan Three Sisters rock formation.",
        "neighbors": ["sydney"]
    }
}



def get_all_locations():
    return sydney_locations

def get_location(location_id):
    return sydney_locations.get(location_id)

def search_by_keyword(keyword):
    keyword = keyword.lower().strip()
    results = []
    
    for loc_id, location in sydney_locations.items():
        if keyword in location['name'].lower():
            results.append(loc_id)
            continue
            
        if keyword in location['category'].lower():
            results.append(loc_id)
            continue
            
        if keyword in location['description'].lower():
            results.append(loc_id)
            continue
        
        for key, value in location.items():
            if key in ['name', 'category', 'description', 'neighbors', 'coordinates']:
                continue
                
            if isinstance(value, str) and keyword in value.lower():
                results.append(loc_id)
                break
                
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, str) and keyword in item.lower():
                        results.append(loc_id)
                        break
                if loc_id in results:
                    break

    return list(dict.fromkeys(results))