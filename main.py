def find_rightmost_set_bit(n):
    if n == 0:
        return 0, 0
    
    # Method 1: Using bit manipulation
    rightmost_value = n & -n
    
    # Method 2: Find position
    position = 1
    temp = n
    while (temp & 1) == 0:
        temp = temp >> 1
        position += 1
    
    return rightmost_value, position

def display_rightmost_set_bit(n):
    if n == 0:
        print("No set bits found (number is 0)")
        return
    
    value, position = find_rightmost_set_bit(n)
    
    print(f"Number: {n} (Binary: {bin(n)})")
    print(f"Rightmost set bit value: {value}")
    print(f"Rightmost set bit position: {position}")
    print(f"Rightmost set bit mask: {bin(value)}")

# Test the function
if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        display_rightmost_set_bit(num)
        
        # Additional examples
        print("\n--- Additional Examples ---")
        test_numbers = [12, 18, 7, 16, 0]
        for test_num in test_numbers:
            print(f"\nTesting {test_num}:")
            display_rightmost_set_bit(test_num)
            
    except ValueError:
        print("Please enter a valid integer.")