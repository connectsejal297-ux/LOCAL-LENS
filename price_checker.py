# Simulated fair-market database for Kerala spots
fair_prices = {
    "Poovar Island Boat Ride": {"fair": 1800, "off_season": 1500},
    "Botanical Garden Munnar": {"fair": 30, "off_season": 30},
    "Kolukkumalai Jeep Safari": {"fair": 2000, "off_season": 1600}
}

def check_quote(spot_name, quoted_price):
    if spot_name not in fair_prices:
        return "Spot not found in local database."
    
    fair = fair_prices[spot_name]["fair"]
    markup_percent = ((quoted_price - fair) / fair) * 100
    
    if markup_percent <= 15:
        status = "FAIR PRICE (Low Risk)"
    elif markup_percent <= 40:
        status = "INFLATED (Moderate Risk)"
    else:
        status = "OVERPRICED / COMMISSION SCAM (High Risk)"
        
    return f"{spot_name} | Quoted: Rs.{quoted_price} | Fair: Rs.{fair} | Markup: {markup_percent:.1f}% -> {status}"

# Demo test
print(check_quote("Poovar Island Boat Ride", 4500))
print(check_quote("Poovar Island Boat Ride", 1900))
