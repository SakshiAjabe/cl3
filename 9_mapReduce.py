# ==========================================================
# MAPREDUCE WEATHER ANALYSIS
# ==========================================================

# Import csv library
import csv

# Import defaultdict for grouping
from collections import defaultdict


# ==========================================================
# MAPPER FUNCTION
# ==========================================================
# Reads CSV file and converts data into:
# (year, temperature)
# ==========================================================

def mapper(file_path):

    # Open CSV file
    with open(file_path, "r") as file:

        # Read CSV data
        reader = csv.reader(file)

        # Skip header row
        next(reader)

        # Read each row
        for row in reader:

            # Extract year
            year = row[0]

            # Extract temperature
            temperature = float(row[1])

            # Return year-temperature pair
            yield year, temperature


# ==========================================================
# SHUFFLE AND SORT FUNCTION
# ==========================================================
# Groups temperatures year-wise
# ==========================================================

def shuffle_sort(mapped_data):

    # Dictionary for grouping
    grouped = defaultdict(list)

    # Group temperatures
    for year, temp in mapped_data:

        grouped[year].append(temp)

    return grouped


# ==========================================================
# REDUCER FUNCTION
# ==========================================================
# Calculates average temperature per year
# ==========================================================

def reducer(grouped_data):

    # Dictionary for final result
    result = {}

    # Process every year
    for year, temps in grouped_data.items():

        # Calculate average
        avg = sum(temps) / len(temps)

        # Store rounded average
        result[year] = round(avg, 2)

    return result


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def main():

    # CSV file name
    file_path = "weather_data.csv"


    # ======================================================
    # STEP 1 — MAP PHASE
    # ======================================================

    mapped = mapper(file_path)


    # ======================================================
    # STEP 2 — SHUFFLE PHASE
    # ======================================================

    grouped = shuffle_sort(mapped)


    # ======================================================
    # STEP 3 — REDUCE PHASE
    # ======================================================

    reduced = reducer(grouped)


    # ======================================================
    # DISPLAY AVERAGE TEMPERATURE
    # ======================================================

    print("\nAverage Temperature Per Year:\n")

    for year, avg in sorted(reduced.items()):

        print(year, "→", avg)


    # ======================================================
    # FIND HOTTEST YEAR
    # ======================================================

    hottest = max(reduced, key=reduced.get)


    # ======================================================
    # FIND COOLEST YEAR
    # ======================================================

    coolest = min(reduced, key=reduced.get)


    # ======================================================
    # FINAL OUTPUT
    # ======================================================

    print("\n🔥 Hottest Year:",
          hottest,
          "with average temperature",
          reduced[hottest])

    print("❄️ Coolest Year:",
          coolest,
          "with average temperature",
          reduced[coolest])


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================

if __name__ == "__main__":

    main()