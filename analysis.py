def analyze_data(data):
    result = {
        "maximum": max(data),
        "minimum": min(data),
        "average": sum(data) / len(data)
    }
    return result
