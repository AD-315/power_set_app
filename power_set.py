"""
Power Set Generator

This program takes a set as input and generates its power set.
"""

def generate_power_set(input_set):
    """
    Generate the power set of a given set.
    
    Args:
        input_set: A list or set of elements
        
    Returns:
        A list of lists representing the power set
    """
    # Convert to list to maintain order
    elements = list(input_set)
    n = len(elements)
    
    # Power set size is 2^n
    power_set_size = 2 ** n
    power_set = []
    
    # Generate all subsets using binary representation
    for i in range(power_set_size):
        subset = []
        for j in range(n):
            # Check if jth bit is set in i
            if (i & (1 << j)) > 0:
                subset.append(elements[j])
        power_set.append(subset)
    
    return power_set


def display_power_set(power_set, original_set):
    """
    Display the power set in a formatted way.
    
    Args:
        power_set: List of subsets
        original_set: Original input set
    """
    print("\n" + "="*60)
    print("POWER SET RESULT")
    print("="*60)
    print(f"\nOriginal Set: {set(original_set)}")
    print(f"Number of elements: {len(original_set)}")
    print(f"Power set size: {len(power_set)} (2^{len(original_set)})")
    print("\nPower Set:")
    print("-"*60)
    
    for i, subset in enumerate(power_set, 1):
        # Display as set notation
        if len(subset) == 0:
            print(f"{i:2}. ∅ (empty set)")
        else:
            print(f"{i:2}. {{{', '.join(map(str, subset))}}}")
    
    print("="*60 + "\n")


def main():
    """Main function to run the power set generator in a loop."""
    print("\n" + "="*60)
    print("POWER SET GENERATOR")
    print("Discrete Mathematics Assignment")
    print("="*60)
    
    while True:
        # Get user input
        print("\nEnter the elements of your set (separated by spaces).")
        print("Example: 1 2 3  or  a b c")
        user_input = input("\nYour set (or type 'q' to quit): ").strip()

        # Check for quit condition
        if user_input.lower() == 'q' or user_input.lower() == 'exit':
            print("\nExiting program. Goodbye!\n")
            break
        
        # Parse input
        elements = user_input.split()
        
        # Remove duplicates (sets don't have duplicates)
        unique_elements = list(dict.fromkeys(elements))
        
        if len(elements) > 0 and len(elements) != len(unique_elements):
            print(f"\nNote: Duplicates removed. Using: {unique_elements}")
        
        # Generate power set
        power_set = generate_power_set(unique_elements)
        
        # Display results
        display_power_set(power_set, unique_elements)


if __name__ == "__main__":
    main()
