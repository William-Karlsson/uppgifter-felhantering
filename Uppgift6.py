def celsius_till_kelvin(celsius):
    if celsius < -273.15:
        raise ValueError("Temperaturen får inte gå längre än den absoluta nollpunkten.") # Behöver inte riktigt try-except:a denna så jag skippar helt enkelt att göra det

    return celsius + 273.15 

print(celsius_till_kelvin(-300))