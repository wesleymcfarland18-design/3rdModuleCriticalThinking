def time_calculator():
    """
    Many people keep time using a 24-hour clock (11 is 11am and 23 is 11pm, 0 is midnight). 
    If it is currently 13 and you set your alarm to go off in 50 hours, it will be 15 (3pm).
    Write a Python program to solve the general version of the above problem. 
    Ask the user for the time now (in hours) and then ask for the number of hours to wait for the alarm. 
    Your program should output what the time will be on a 24-hour clock when the alarm goes off.
    """
    # Input current time
    try:
        current_time_24 = int(input("Enter the current hour (0-23): "))
    # Ensure hour is between 0 & 23
        if not (0 <= current_time_24 <= 23):
            print("Error: The current hour must be between 0 and 23.")
            return
    except ValueError:
        print("Invalid input. Please enter whole numbers only.")
        return
    while True:
        try:
            wait_time_hours = int(input("Enter the waiting time in hours: "))
            if wait_time_hours >= 0:
                break  # Exit the loop if input is valid
            else:
                print("Wait time cannot be a negative number. Please try again.")
        except ValueError:
            print("Invalid input for wait time. Please enter a whole number.")
            return

    # Calculate the current time and the wait time
    final_time_24 = (current_time_24 + wait_time_hours) % 24

    # Convert the 24-hour time to 12-hour time
    # This handles the special cases for midnight (0) and noon (12)
    if final_time_24 == 0:
        final_time_12 = 12
        meridian = "AM"
    elif 1 <= final_time_24 <= 11:
        final_time_12 = final_time_24
        meridian = "AM"
    elif final_time_24 == 12:
        final_time_12 = 12
        meridian = "PM"
    else:  # 13-23
        final_time_12 = final_time_24 - 12
        meridian = "PM"

    # Display the results
    print(f"\nAfter waiting {wait_time_hours} hours:")
    print(f"24-hour clock: {final_time_24:02d}00")
    print(f"12-hour clock: {final_time_12}:00 {meridian}")

# Run the program
time_calculator()
