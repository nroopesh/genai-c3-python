from utils.ride import (
    calculate_fare,
    get_traffic_multiplier
)

distance = float(input("Enter distance in kilometers: "))
traffic = input("Enter traffic condition (high, medium, low): ").lower()
ride_type = input("Enter ride type (economy, comfort, premium): ").lower()

if ride_type == "economy":
    base_fare = 50
    per_km = 12
elif ride_type == "comfort":
    base_fare = 80
    per_km = 18
elif ride_type == "premium":
    base_fare = 100
    per_km = 25

basic_fare = calculate_fare(distance, base_fare, per_km)
traffic_multiplier = get_traffic_multiplier(traffic)
total_fare = basic_fare * traffic_multiplier    

print(f"Total fare for your ride is: {total_fare:.2f}")

if (traffic == "high" and distance > 10):
    recommendation = ("Heavy traffic expected for long distances.",
                    "Consider Starting your ride earlier")
elif (traffic == "medium"):
    recommendation = ("Moderate traffic expected.")
else:
    recommendation = ("Traffic is light. Enjoy your ride!")

print("Recommendation:", recommendation)