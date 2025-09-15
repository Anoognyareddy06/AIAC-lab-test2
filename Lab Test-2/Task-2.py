from typing import List, Optional

def calculate_average(scores: List[float]) -> Optional[float]:
    """
    Calculate the average of a list of numeric scores.

    Args:
        scores (List[float]): A list of floating-point numbers representing scores.

    Returns:
        Optional[float]: The average of the scores if the list is not empty,
                         otherwise None.
    """
    if not scores:  # Handle empty list
        return None
    return sum(scores) / len(scores)


def main() -> None:
    """
    Main program to read user input, calculate the average,
    and display the result with error handling.
    """
    try:
        # Get input from the user
        user_input: str = input("Enter grades separated by spaces: ").strip()

        # Convert input string to list of floats
        scores: List[float] = [float(x) for x in user_input.split()]

        # Calculate average
        average: Optional[float] = calculate_average(scores)

        # Display result
        if average is None:
            print("No grades were entered.")
        else:
            print(f"The average grade is: {average:.2f}")

    except ValueError:
        print("Error: Please enter valid numbers only.")


if __name__ == "__main__":
    main()

