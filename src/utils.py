from datetime import datetime

def today():
    return datetime.now().strftime("%d/%m/%Y")
