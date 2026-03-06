def parse_report(line: str) -> list[int]:
    """Parse a line of text into a list of integers representing one report's levels."""
    return [int(x) for x in line.split()]


def get_adjacent_differences(levels: list[int]) -> list[int]:
    """Return the list of differences between each pair of adjacent levels."""
    return [levels[i + 1] - levels[i] for i in range(len(levels) - 1)]


def is_gradually_increasing(differences: list[int]) -> bool:
    """Return True if every step is an increase of between 1 and 3 (inclusive)."""
    return all(1 <= diff <= 3 for diff in differences)


def is_gradually_decreasing(differences: list[int]) -> bool:
    """Return True if every step is a decrease of between 1 and 3 (inclusive)."""
    return all(-3 <= diff <= -1 for diff in differences)


def is_safe_report(levels: list[int]) -> bool:
    """
    Determine whether a report is safe.
    A report is safe if all levels are either gradually increasing or gradually
    decreasing, with each adjacent pair differing by at least 1 and at most 3.
    """
    differences = get_adjacent_differences(levels)
    return is_gradually_increasing(differences) or is_gradually_decreasing(differences)


def count_safe_reports(filepath: str) -> int:
    """Read the file, parse each line as a report, and count how many are safe."""
    safe_count = 0
    with open(filepath, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            levels = parse_report(line)
            if is_safe_report(levels):
                safe_count += 1
    return safe_count


def main():
    """
    Read reactor reports from DataList.txt and print the number of safe ones.

    Data source: https://adventofcode.com/2024/day/2/input

    Input format — one report per line, levels separated by spaces:
        85 86 87 88 85
        30 32 35 36 36
        ...
        35 33 32 30 27 24 21 18
        69 67 64 63 61 60 58 55
    """
    filepath = "DataList.txt"
    safe_count = count_safe_reports(filepath)
    print(f"Number of safe reports: {safe_count}")


if __name__ == "__main__":
    main()
