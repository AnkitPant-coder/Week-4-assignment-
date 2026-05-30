#========================================================
# After heavy monsoon rains, the Koshi River in eastern Nepal often floods 
# nearby villages.The government has placed water-level sensors along the 
# river. You are helping the Department of Hydrology write a simple program 
# that reads each sensor's water level and tells field workers whether they need 
# to act.
#========================================================

# Sensor readings (in meters)

sensors = {
    ("Chatara", 2.8),
    ("Tribeni Ghat", 5.4),
    ("Sunsari Bridge", 1.9),
    ("Koshi Barrage", 4.1),
    ("Saptakoshi Camp", 6.0),
}

# Function to check water levels and alert field workers

def check_water_levels(location, level_metres):

    # Safe level threshold (in meters)
    if level_metres < 3.0:
        return f"Location: {location} - Water level is {level_metres}m. Status: Safe. No action needed."
    
    # Warning level threshold (in meters)

    elif 3.0 <= level_metres < 5.0:
        return f"Location: {location} - Water level is {level_metres}m. Status: Warning. Field workers should monitor the situation closely."
    
    # Danger level threshold (in meters)

    else:
        return f"Location: {location} - Water level is {level_metres}m. Status: Danger. Immediate action required! Evacuate if necessary."
    
# Check water levels for each sensor and print alerts

for location, level in sensors:
    alert_message = check_water_levels(location, level)
    print(alert_message)
    