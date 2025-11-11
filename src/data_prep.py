import pandas as pd

def create_dataset():
    data = [
        {"name": "Boho Dress", "desc": "Flowy, earthy tones perfect for summer festivals and bohemian vibes.", "vibes": ["boho", "earthy", "festival"]},
        {"name": "Street Hoodie", "desc": "Bold oversized hoodie with urban graffiti design.", "vibes": ["urban", "casual", "energetic"]},
        {"name": "Formal Blazer", "desc": "Elegant black blazer suitable for corporate and evening events.", "vibes": ["formal", "chic", "minimal"]},
        {"name": "Cozy Sweater", "desc": "Soft wool sweater ideal for winter comfort and cozy days.", "vibes": ["cozy", "warm", "comfort"]},
        {"name": "Denim Jacket", "desc": "Classic denim with modern cut for street-style enthusiasts.", "vibes": ["urban", "trendy", "cool"]},
        {"name": "Sporty Sneakers", "desc": "Lightweight sneakers for an energetic, athletic lifestyle.", "vibes": ["sporty", "energetic", "active"]},
        {"name": "Beach Sandals", "desc": "Relaxed, easy-wear sandals perfect for beach vacations.", "vibes": ["beach", "casual", "relaxed"]},
        {"name": "Glam Evening Gown", "desc": "Shiny sequin gown for parties and red-carpet vibes.", "vibes": ["glam", "chic", "party"]},
        {"name": "Vintage Jacket", "desc": "Retro leather jacket inspired by 80s fashion trends.", "vibes": ["vintage", "bold", "retro"]}
    ]
    return pd.DataFrame(data)
