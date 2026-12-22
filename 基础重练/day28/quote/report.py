def by_cny(data):
    return sorted(data,key=lambda c:c.cny,reverse=True)

def over_min(data,min_cny):
    return [c.name for c in data if c.cny >= min_cny]