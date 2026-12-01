
# Open text file
f = open("sample.txt", "r")

# Read complete file
data = f.read()

# Count characters, words and lines
characters = len(data)
words = len(data.split())
lines = len(data.splitlines())

# Display results
print("Number of lines:", lines)
print("Number of words:", words)
print("Number of characters:", characters)

# Close file
f.close()
