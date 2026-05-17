def main(): # Main program
    while True:
        print("\nFuel Cost Calculator")
        print("1. Calculate Trip Cost")
        print("2. Quit")

        choice = int(input("Choose option 1 or 2"))

        if choice == 1:
            trip_name, miles_to_drive, vehicle_mpg, fuel_price, budget = trip_info()
            gallons = fuel_needed(miles_to_drive, vehicle_mpg)
            cost = fuel_cost(gallons, fuel_price)

            budget_status = total_budget(cost, budget)
            trip_report(trip_name, miles_to_drive, vehicle_mpg, fuel_price, gallons, cost, budget, budget_status)
            
        elif choice == 2:
            print("Goodbye")
            break
        else:
            print("invalid Option")
            break

# Gets all trip information from user
def trip_info():
    trip_name = input("\nWhat is this trip for: ")
    miles_to_drive = float(input("How many miles is this trip: "))
    vehicle_mpg = float(input("What is your vehicles MPG: "))
    fuel_price = float(input("What is the price per gallon of fuel: "))
    budget = float(input("What is your fuel budget: "))

    return trip_name, miles_to_drive, vehicle_mpg, fuel_price, budget

# Calculates total fuel needed for the trip
def fuel_needed(miles_to_drive, vehicle_mpg):
    gallons = miles_to_drive / vehicle_mpg
    return gallons

# Calculates total cost of fuel for the trip
def fuel_cost(gallons, fuel_price):
    cost = gallons * fuel_price
    return cost

# Figures over, under, even budget and returns a message
def total_budget(cost, budget):
    if cost < budget:
        return f"a surplus of ${budget - cost:.2f}"
    elif cost > budget:
        return f"you need ${cost - budget:.2f} more"
    else:
        return "you broke even on your fuel budget"

# Full report for the user to review
def trip_report(trip_name, miles_to_drive, vehicle_mpg, fuel_price, gallons, cost, budget, budget_status):
    print(f"\nTrip name: {trip_name}")
    print(f"Miles to drive: {miles_to_drive:.2f}")
    print(f"Vehicle MPG: {vehicle_mpg}")
    print(f"Price of fuel: {fuel_price:.2f}")
    print(f"Gallons needed: {gallons:.2f}")
    print(f"Total fuel cost: {cost:.2f}")
    print(f"Your budget: {budget}")
    print(f"Your budget result: {budget_status}")
    

main()
