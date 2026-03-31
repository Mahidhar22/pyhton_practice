file_list = ['report.csv', 'data.xlsx', 'summary.docx', 'report.csv', 'data.csv']

# Set to track seen files
seen_files = set()
duplicate_found = False

# Iterate through the list
for file in file_list:
    if file in seen_files:
        duplicate_found = True
        break
    else:
        seen_files.add(file)

# Output result
if duplicate_found:
    print("duplicate found")
else:
    print("All file are unique")
