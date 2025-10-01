"""
Advanced Python Practice Tasks - Work Requirement 2
Solutions for at least 5 exercises combining Module 2 and 3 skills
"""

import os
import json
import random

# Why these imports?
# - os: Provides operating system interface (though not actively used, good practice for file operations)
# - json: Essential for reading/writing JSON configuration files (Exercise 6)
# - random: Needed for generating unpredictable math quiz questions (Exercise 4)


# Exercise 1: File to List Converter
def file_to_list_converter():
    """
    Exercise 1: File to List Converter
    Prompts user for filename, reads lines into list, strips whitespace,
    and handles file not found errors.
    """
    print("\n=== Exercise 1: File to List Converter ===")

    # Why create a sample file?
    # This ensures users have something to test with immediately, demonstrating
    # both file creation and the whitespace-stripping functionality
    sample_filename = "sample.txt"
    try:
        with open(sample_filename, 'w') as f:
            # Intentionally include whitespace to show the cleaning effect
            f.write("  Hello World  \n")
            f.write("Python Programming\n")
            f.write("   File Processing   \n")
            f.write("Exercise 1\n")
        print(f"Created sample file '{sample_filename}' for testing")
    except Exception as e:
        print(f"Warning: Could not create sample file: {e}")

    while True:
        print(f"\nSuggested files to try: {sample_filename}, settings.json")
        filename = input("Enter a filename to read (or 'q' to quit): ").strip()

        if filename.lower() == 'q':
            print("Exiting file converter.")
            break

        try:
            with open(filename, 'r') as file:
                lines = file.readlines()

            # How list comprehension works here:
            # [line.strip() for line in lines] creates a new list where each element
            # is the result of calling .strip() on each line from the original list
            # This removes leading/trailing whitespace including \n newline characters
            cleaned_lines = [line.strip() for line in lines]

            print(f"\nFile '{filename}' contents:")
            print("Raw lines:", lines)  # Shows original with \n and whitespace
            print("Cleaned list:", cleaned_lines)  # Shows processed result
            print(f"Total lines: {len(cleaned_lines)}")

        except FileNotFoundError:
            print(f"Error: The file '{filename}' does not exist.")
        except Exception as e:
            # Why catch general Exception?
            # Files might have permission issues, encoding problems, etc.
            print(f"Error reading file: {e}")

        continue_reading = input("\nRead another file? (y/n): ").strip().lower()
        if continue_reading != 'y' and continue_reading != 'yes':
            print("Exiting file converter.")
            break


# Exercise 2: Task List Manager
# Why create modules dynamically instead of separate files?
# This approach keeps everything self-contained in one file for educational purposes,
# while still demonstrating proper module import concepts

def create_tasks_module():
    """Create the tasks.py module for Exercise 2

    Why this approach?
    - Demonstrates dynamic file creation
    - Shows how Python modules are just .py files
    - Keeps the exercise self-contained
    """
    tasks_content = '''"""
Tasks module for Exercise 2: Task List Manager
Contains functions to add and remove tasks from a list
"""

def add_task(task_list, task):
    """Add a task to the task list"""
    task_list.append(task)
    return task_list

def remove_task(task_list, task):
    """Remove a task from the task list if it exists"""
    if task in task_list:
        task_list.remove(task)
    else:
        print(f"Task '{task}' not found in the list.")
    return task_list
'''

    with open('tasks.py', 'w') as f:
        f.write(tasks_content)

def task_list_manager():
    """
    Exercise 2: Task List Manager
    Uses imported tasks module to manage a task list
    """
    print("\n=== Exercise 2: Task List Manager ===")

    # Create the tasks module
    create_tasks_module()

    # Why import here instead of at the top?
    # The module doesn't exist until we create it, so we must import after creation
    # This demonstrates dynamic module loading
    import tasks

    task_list = []

    print("Task List Manager - Available commands:")
    print("  add <task>      - Add a task")
    print("  remove <task>   - Remove a task by name")
    print("  remove <number> - Remove a task by number")
    print("  list            - Show all tasks")
    print("  q               - Exit")
    print("Type 'q' to exit")

    while True:
        user_input = input("\nEnter command: ").strip()

        if user_input.lower() == "q":
            break

        if user_input.startswith("add "):
            task = user_input[4:]  # Remove "add " prefix
            tasks.add_task(task_list, task)
            print(f"Added task: {task}")

        elif user_input.startswith("remove "):
            to_remove = user_input[7:]  # Remove "remove " prefix

            # How dual removal system works:
            # 1. Check if input is numeric (user wants to remove by position)
            # 2. If numeric, use list.pop() for direct index removal
            # 3. If text, use our custom remove_task() function for name matching
            # Why both? Different user preferences and use cases
            if to_remove.isdigit():
                task_number = int(to_remove)
                if 1 <= task_number <= len(task_list):
                    # Convert 1-based user input to 0-based Python indexing
                    removed_task = task_list.pop(task_number - 1)
                    print(f"Removed task {task_number}: {removed_task}")
                else:
                    print(f"Invalid task number. Please use 1-{len(task_list)}")
            else:
                # Remove by task name using our imported function
                tasks.remove_task(task_list, to_remove)

        elif user_input.lower() == "list":
            if task_list:
                print("Current tasks:")
                for i, task in enumerate(task_list, 1):
                    print(f"  {i}. {task}")
            else:
                print("No tasks in the list.")

        else:
            print("Invalid command. Use 'add <task>', 'remove <task/number>', or 'list'")

        print(f"Current tasks: {task_list}")


# Exercise 4: Math Quiz with Exception Handling
def math_quiz():
    """
    Exercise 4: Math Quiz with Exception Handling
    Generates random math problems and handles invalid input
    """
    print("\n=== Exercise 4: Math Quiz with Exception Handling ===")

    while True:
        # Why use random.randint(1, 100)?
        # Range 1-100 provides numbers that are:
        # - Easy to calculate mentally (educational value)
        # - Large enough to be challenging
        # - Avoids negative numbers or zero (keeps it simple)
        num1 = random.randint(1, 100)
        num2 = random.randint(1, 100)
        correct_answer = num1 + num2

        print(f"\nSolve this: {num1} + {num2} = ?")

        try:
            user_answer = int(input("Your answer: "))

            if user_answer == correct_answer:
                print("Correct! Well done!")
            else:
                print(f"Incorrect. The correct answer is {correct_answer}")

        except ValueError:
            print("Invalid input! Please enter a number.")

        play_again = input("Play again? (y/n): ").lower()
        if play_again != 'y':
            break


# Exercise 6: JSON Settings Handler
def json_settings_handler():
    """
    Exercise 6: JSON Settings Handler
    Creates, reads, and modifies a JSON settings file
    """
    print("\n=== Exercise 6: JSON Settings Handler ===")

    settings_file = "settings.json"
    # Why these specific default values?
    # - "dark": Most developers prefer dark themes (easier on eyes)
    # - 80: Reasonable volume level (not too loud, not too quiet)
    # - "english": Safe assumption for international compatibility
    default_settings = {"theme": "dark", "volume": 80, "language": "english"}

    try:
        # Try to read existing settings
        with open(settings_file, 'r') as f:
            settings = json.load(f)
        print("Loaded existing settings.")

    except FileNotFoundError:
        # Create default settings file if it doesn't exist
        settings = default_settings
        with open(settings_file, 'w') as f:
            json.dump(settings, f, indent=2)
        print("Created new settings file with defaults.")

    except json.JSONDecodeError:
        # Why handle JSONDecodeError separately?
        # User might have manually edited the file and broken the JSON format
        # This provides specific feedback rather than generic error handling
        print("Error: Invalid JSON in settings file. Using defaults.")
        settings = default_settings

    while True:
        # Display current settings
        print("\nCurrent settings:")
        for key, value in settings.items():
            print(f"  {key}: {value}")

        # Ask user what to do
        print("\nAvailable settings:")
        setting_names = list(settings.keys())
        for i, setting in enumerate(setting_names, 1):
            print(f"  {i}. {setting}")
        print("Enter a number (1-3), 'view', or 'q'")
        user_input = input("What would you like to do? ").strip()

        if user_input.lower() == "q":
            print("Exiting settings manager.")
            break

        elif user_input.lower() == "view":
            continue  # Just show settings again

        elif user_input.isdigit():
            setting_number = int(user_input)
            if 1 <= setting_number <= len(setting_names):
                setting_to_change = setting_names[setting_number - 1]  # Convert to 0-based index
            else:
                print(f"Invalid number. Please use 1-{len(setting_names)}")
                continue

            # Special handling for theme setting
            if setting_to_change == "theme":
                print("Theme options:")
                print("  1. Dark")
                print("  2. Light")
                print("  3. Auto")
                theme_choice = input("Choose theme (1-3) or enter custom value: ").strip()

                if theme_choice == "1":
                    new_value = "dark"
                elif theme_choice == "2":
                    new_value = "light"
                elif theme_choice == "3":
                    new_value = "auto"
                else:
                    new_value = theme_choice  # Allow custom theme names

            # Special handling for language setting
            elif setting_to_change == "language":
                print("Language options:")
                print("  1. NO - Norsk")
                print("  2. EN - English")
                print("  3. DK - Dansk")
                print("  4. SE - Svenska")
                lang_choice = input("Choose language (1-4) or enter custom value: ").strip()

                if lang_choice == "1":
                    new_value = "norsk"
                elif lang_choice == "2":
                    new_value = "english"
                elif lang_choice == "3":
                    new_value = "dansk"
                elif lang_choice == "4":
                    new_value = "svenska"
                else:
                    new_value = lang_choice  # Allow custom language names

            else:
                new_value = input(f"Enter new value for {setting_to_change}: ")

            # How type conversion works:
            # JSON stores everything as strings when input by user
            # We need to convert back to appropriate Python types
            # Volume should be numeric for audio level calculations
            if setting_to_change == "volume":
                try:
                    new_value = int(new_value)
                except ValueError:
                    # Why allow invalid volume as string?
                    # Graceful degradation - don't crash, just warn user
                    print("Volume must be a number. Keeping as string.")

            settings[setting_to_change] = new_value

            # Write updated settings back to file
            try:
                with open(settings_file, 'w') as f:
                    json.dump(settings, f, indent=2)
                print(f"Updated {setting_to_change} to {new_value}")
                print("Settings saved successfully!")

            except Exception as e:
                print(f"Error saving settings: {e}")

        else:
            print("Invalid command. Enter a number (1-3), 'view', or 'q'")


# Exercise 8: Simple Calculator Module
def create_calculator_module():
    """Create the calculator.py module for Exercise 8"""
    calculator_content = '''"""
Calculator module for Exercise 8: Simple Calculator Module
Contains basic mathematical operations
"""

def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract y from x"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide x by y, raises ZeroDivisionError if y is 0"""
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return x / y
'''

    with open('calculator.py', 'w') as f:
        f.write(calculator_content)

def simple_calculator():
    """
    Exercise 8: Simple Calculator Module
    Uses imported calculator module to perform operations
    """
    print("\n=== Exercise 8: Simple Calculator Module ===")

    # Create the calculator module
    create_calculator_module()

    # Import the calculator module
    import calculator

    # How the operations dictionary pattern works:
    # Instead of multiple if/elif statements, we map operator symbols
    # to their corresponding functions. This makes the code:
    # - More readable and maintainable
    # - Easier to extend with new operations
    # - Follows the "dispatch table" design pattern
    operations = {
        '+': calculator.add,
        '-': calculator.subtract,
        '*': calculator.multiply,
        '/': calculator.divide
    }

    print("Calculator - Type 'q' to quit")

    while True:
        try:
            # Get user input
            print("\n" + "="*30)
            first_input = input("Enter first number (or 'q' to quit): ").strip()

            if first_input.lower() == 'q':
                print("Exiting calculator.")
                break

            num1 = float(first_input)
            operation = input("Enter operation (+, -, *, /): ").strip()

            if operation.lower() == 'q':
                print("Exiting calculator.")
                break

            second_input = input("Enter second number: ").strip()

            if second_input.lower() == 'q':
                print("Exiting calculator.")
                break

            num2 = float(second_input)

            if operation in operations:
                try:
                    # How function lookup and calling works:
                    # operations[operation] retrieves the function object
                    # (num1, num2) calls that function with arguments
                    # This is equivalent to: calculator.add(num1, num2) for '+'
                    result = operations[operation](num1, num2)
                    print(f"Result: {num1} {operation} {num2} = {result}")

                except ZeroDivisionError as e:
                    # Why catch ZeroDivisionError specifically?
                    # Division by zero is a mathematical impossibility
                    # Our calculator module raises this exception explicitly
                    print(f"Error: {e}")

            else:
                print("Invalid operation. Please use +, -, *, or /")

        except ValueError:
            print("Invalid input! Please enter valid numbers.")

        # Ask if user wants to continue
        continue_calc = input("\nPerform another calculation? (y/n): ").strip().lower()
        if continue_calc != 'y' and continue_calc != 'yes':
            print("Exiting calculator.")
            break


# Main function to run all exercises
def main():
    """Main function to demonstrate all exercises"""
    print("Advanced Python Practice Tasks - Work Requirement 2")
    print("=" * 50)

    # Why use a dictionary for exercises?
    # This creates a clean mapping between user input and function calls
    # The tuple format (name, function) allows us to:
    # - Display friendly names to users
    # - Store function references for easy calling
    # - Add/remove exercises without changing the menu logic
    exercises = {
        "1": ("File to List Converter", file_to_list_converter),
        "2": ("Task List Manager", task_list_manager),
        "4": ("Math Quiz with Exception Handling", math_quiz),
        "6": ("JSON Settings Handler", json_settings_handler),
        "8": ("Simple Calculator Module", simple_calculator)
    }

    while True:
        print("\nAvailable exercises:")
        for key, (name, _) in exercises.items():
            print(f"  {key}. {name}")
        print("  q. Quit")

        choice = input("\nSelect an exercise (1,2,4,6,8) or 'q' to quit: ").strip()

        if choice.lower() == 'q':
            print("Goodbye!")
            break

        if choice in exercises:
            name, func = exercises[choice]
            func()
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()