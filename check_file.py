file_path = "Training Dataset.arff"

with open(file_path, "r", errors="ignore") as f:
    lines = f.readlines()

print("Total lines:", len(lines))
print("First 20 lines:")
for line in lines[:20]:
    print(line.strip())

