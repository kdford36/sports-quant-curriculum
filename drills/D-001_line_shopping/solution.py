def best_prices(quotes): 
    best = {} 

    for q in quotes: 

        if q["price"] is None: 
            continue 

        key = (q["game"], q["side"]) 
        if key not in best: 
            best[key] = (q["book"], q["price"])
        elif q["price"] > best[key][1]: 
            best[key] = (q["book"], q["price"]) 

    return best 

def quote_counts(quotes): 
    out = {}

    for q in quotes: 
        key = q["book"]
        if key not in out: 
            out[key] = 0
        if q["price"] is None: 
            continue
        else: 
            out[key] += 1
    return out 

if __name__ == "__main__":
    quotes = [
    {"game": "LAL@PHX", "side": "LAL", "book": "draftkings", "price": -110},
    {"game": "LAL@PHX", "side": "LAL", "book": "fanduel", "price": -105},
    {"game": "LAL@PHX", "side": "LAL", "book": "betmgm", "price": None},
    {"game": "LAL@PHX", "side": "PHX", "book": "draftkings", "price": -110},
    {"game": "LAL@PHX", "side": "PHX", "book": "fanduel", "price": -115},
    {"game": "LAL@PHX", "side": "PHX", "book": "betmgm", "price": 100},
]   
    print(best_prices(quotes))
    print(quote_counts(quotes))