while True:
    try:
        my_input = input("Enter voltage (v) or 'exist' to stop")
        if my_input == 'exist':
            break
        voltage = float(input("Enter voltage : "))
        resistance = float(input("Enter resistance(Ohm:s): "))
        if resistance != 0:
            current = voltage/resistance
        # calculating power
            power = voltage * current
            print("current (A):", current)
            print("power (W):", power)
        else:
            print("Error:Resistance cannot be zero")
    except ValueError:
        print("Invalid input. Please enter numbers only")
