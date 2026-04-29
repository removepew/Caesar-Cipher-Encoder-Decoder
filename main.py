"""
To clear any confusion,
"Encoding" shifts ASCII character number left
"Decoding" shifts ASCII character number right
Program will default to english letters & numbers only (0 -> 128)
"""
# The amount the ASCII code will shift
CYCLES = 5

MAX_ASCII = 127
MIN_ASCII = 32

def check_overflow(char):
    if ord(char) + CYCLES > MAX_ASCII:
        cycle_difference = ord(char) + CYCLES - MAX_ASCII - 1
        print(f"{chr(MAX_ASCII + cycle_difference)}, {MAX_ASCII + cycle_difference}")
        return chr(MIN_ASCII + cycle_difference)
    else:
        return chr(ord(char) + CYCLES)

def check_underflow(char):
    if ord(char) - CYCLES < MIN_ASCII:
        cycle_difference = MIN_ASCII - (ord(char) - CYCLES)
        print(f"{chr(MAX_ASCII - cycle_difference)}, {MAX_ASCII - cycle_difference}")
        return chr(MAX_ASCII - cycle_difference)
    else:
        return chr(ord(char) - CYCLES)

# Continually ask for user action
while True:
    print("Press CTRL + C to exit")
    shouldEncode = 1
    
    try:
        # Prevent runtime error if the user doesn't enter a recognized command
        shouldEncode = int(input("1 to Encode\n2 to Decode\n"))
    except:
        # Notify the user we couldn't recognize the command
        print("Unrecognized command, quitting...")
        quit()
        
    # Turn our value into a bool, for easier readability
    if shouldEncode == 1:
        print("Mode set to Encode")
        shouldEncode = True
    else:
        print("Mode set to Decode")
        shouldEncode = False

    
    # Ask for file location
    file_path = str(input("Enter the desired file path: "))

    # A place to temporarily hold file data
    content_table = []

    # Reminder of our current operation
    if shouldEncode:
        print("Encoding...")
    else:
        print("Decoding...")


    # Try to open and read the contents of the file to
    # store the data in the temporary table
    try:
        with open(file_path, "r") as file:
            for line in file:
                content_table.append(line.strip())
        
    except Exception as problem:
        print(f"An error occured reading file data...\n{problem}")

    # We have the data, let's write in the file now
    # with the stored data, iterating through each
    # character to shift it's ASCII character code

    # Try to open and write the contents of the file to
    # the stored data, shifting the ASCII character codes
    try:
        # Perform the encoding check before loop
        # to avoid unnecessary performance issues

        if shouldEncode:
            with open(file_path, "w") as file:
                # Iterate through each line of our stored data
                for line in content_table:

                    # List comprehension, loop through each character
                    # and shift it based on Cycles
                    new_line = "".join(list(map(check_underflow, list(line))))

                    # Write the new line into the file
                    file.write(new_line + "\n")

                    # Print an affirmation confirming the operation was successful
                    print("Operation Finished.")


        else:
            with open(file_path, "w") as file:
                # Iterate through each line of our stored data
                for line in content_table:
                    
                    # List comprehension, loop through each character
                    # and shift it based on Cycles
                    new_line = "".join(list(map(check_overflow, list(line))))

                    # Write the new line into the file
                    file.write(new_line + "\n")
                
                # Print an affirmation confirming the operation was successful
                print("Operation Finished.")
        
    except Exception as problem:
        print(f"An error occured writing new data...\n{problem}")
    


    
    

