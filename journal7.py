import sys

if len(sys.argv) < 2:
    print("Usage: python scores.py <score1> <score2> ...")
    sys.exit(1)

# Convert arguments to integers
scores = list(map(int, sys.argv[1:]))

total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Sum of scores:", total)
print("Average of scores:", average)
print("Maximum score:", maximum)
print("Minimum score:", minimum)
