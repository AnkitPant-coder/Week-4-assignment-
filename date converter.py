#==========================================================================
#A bank in Nepal stores customer dates in both Bikram Sambat (BS) and 
#Gregorian (AD) calendars — citizenship cards come in BS, but the core 
#banking software uses AD. Staff need a function that converts between the 
#two and formats the result depending on where it will be used.
#==========================================================================

# List of months in the Bikram Sambat calendar

bs_months = [
    "Baisakh", "Jestha", "Ashadh", "Shrawan", "Bhadra", "Ashwin",
    "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra"
]

# Customer data with dates in Bikram Sambat (BS) format

customers = [
    {"name": "Ramesh Thapa", "date": "1985-06-24", "cal": "AD", "need": "BS"},
    {"name": "Sunita Karki", "date": "2055-09-10", "cal": "BS", "need": "AD"},
    {"name": "Bikash Rai", "date": "1998-11-30", "cal": "AD", "need": "BS"},
    {"name": "Anjali Gurung", "date": "2040-01-05", "cal": "BS", "need": "AD"}
]

# Function to convert dates between Bikram Sambat (BS) and Gregorian (AD) calendars

def convert_date(date_str, from_cal, to_cal):

    # Split date into components (year, month, day)

    year, month, day = map(int, date_str.split("-"))

    # Return same date if calendars are the same

    if from_cal == to_cal:
        return date_str
    
    # Convert from AD to BS
    
    if from_cal == "AD" and to_cal == "BS":
        year += 56 

    # Convert from BS to AD

    elif from_cal == "BS" and to_cal == "AD":
        year -= 56

    # Return formatted date 

    return f"{year:04d}-{month:02d}-{day:02d}"

# Process each customer's date conversion and print results

for customer in customers:

    # Convert customer date to the needed calendar format

    converted = convert_date (
        customer["date"], customer["cal"], customer["need"]
    )

# Print the result in a user-friendly format

    print(f"{customer['name']} - Original: {customer['date']} ({customer['cal']}) -> Converted: {converted} ({customer['need']})")
    