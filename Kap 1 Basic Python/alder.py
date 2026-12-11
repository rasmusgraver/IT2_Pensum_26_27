
def kjøretøy(alder:int) -> str:
    if alder >= 18:
        return "bil"
    if alder >= 16:
        return "moped"
    if alder >= 12:
        return "elsparkesykkel"
    return "ingenting"

