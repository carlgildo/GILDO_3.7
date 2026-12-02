"""Assessment 3.7 - Sorting Algorithms (Insertion Sort)

Full name: Carl Anderson Gildo

Rules from the assessment:
  * Create an array from the letters of the full name.
  * Two arrays: unsorted and sorted.
  * Duplicate letters are discarded.
  * Symbols (anything that is not a letter, such as spaces, - . , ' 1 2 3) are excluded.
"""


def clean_letters(full_name):
    """Keep letters only (A-Z). Symbols, digits and spaces are excluded."""
    return [ch.upper() for ch in full_name if ch.isascii() and ch.isalpha()]


def remove_duplicates(letters):
    """Discard duplicate letters, keeping the first time each letter appears."""
    unique = []
    for ch in letters:
        if ch not in unique:
            unique.append(ch)
    return unique


def insertion_sort(array):
    """Sort a list A to Z using Insertion Sort. Returns a NEW sorted list."""
    result = array.copy()              # keep the unsorted array untouched
    for i in range(1, len(result)):
        key = result[i]                # element to insert into the sorted part
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]  # shift larger element to the right
            j -= 1
        result[j + 1] = key            # drop the key into its correct place
    return result


def main():
    full_name = input("Enter your full name [Carl Anderson Gildo]: ").strip()
    if not full_name:
        full_name = "Carl Anderson Gildo"

    letters = clean_letters(full_name)
    unsorted_array = remove_duplicates(letters)
    sorted_array = insertion_sort(unsorted_array)

    print()
    print("Full name       :", full_name)
    print("Letters only    :", letters)
    print("Unsorted array  :", unsorted_array)
    print("Sorted array    :", sorted_array)


if __name__ == "__main__":
    main()
