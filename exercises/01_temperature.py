
def convert_temp():
    try:
        temp = float(input("Enter the temperature value: "))
        unit = input("Enter the unit (C for Celsius, F for Fahrenheit): ").strip().upper()
        
        if unit == 'C':
            converted = (temp * 9/5) + 32
            print(f"{temp}°C is equal to {converted:.2f}°F")
        elif unit == 'F':
            converted = (temp - 32) * 5/9
            print(f"{temp}°F is equal to {converted:.2f}°C")
        else:
            print("Error: Invalid unit indicator. Please enter 'C' or 'F'.")
            
    except ValueError:
        print("Error: Input conversion failed. Please provide a valid numerical value.")

if __name__ == "__main__":
    convert_temp()