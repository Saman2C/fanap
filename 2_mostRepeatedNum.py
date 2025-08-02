def most_repeated_number(numbers):
    if not numbers:
        return None
    
    # Count occurrences of each number
    count_dict = {}
    for num in numbers:
        count_dict[num] = count_dict.get(num, 0) + 1
    
    # Find the number with maximum occurrences
    max_count = max(count_dict.values())
    for num, count in count_dict.items():
        if count == max_count:
            return num
    
    return None

# Example usage
if __name__ == "__main__":
    test_list = [1, 3, 2, 3, 4, 3, 2, 1, 3]
    result = most_repeated_number(test_list)
    print(f"The most repeated number is: {result}")