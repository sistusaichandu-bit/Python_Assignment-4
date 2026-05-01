# Step 1: Take input and write to file
text = input("Enter text to write to the file: ")

with open("output.txt", "w") as file:
    file.write(text + "\n")

print("Data successfully written to output.txt.")

# Step 2: Append additional data
more_text = input("\nEnter additional text to append: ")

with open("output.txt", "a") as file:
    file.write(more_text + "\n")

print("Data successfully appended.")

# Step 3: Read and display final content
print("\nFinal content of output.txt:\n")

with open("output.txt", "r") as file:
    content = file.read()
    print(content)