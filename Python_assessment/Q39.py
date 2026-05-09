"""Read a CSV file containing student attendance records and display students with attendance below 75%."""

import csv
# Read CSV file
filename = input("Enter the CSV filename (with .csv extension): ")  
try:    
    with open(filename, 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header row
        
        print("\nStudents with Attendance Below 75%:")
        found = False
        
        for row in reader:
            name = row[0]
            attendance = float(row[1])
            
            if attendance < 75:
                print(f"{name} - {attendance}%")
                found = True
        
        if not found:
            print("No students with attendance below 75%.")
except FileNotFoundError:    
    print("Error: File not found. Please check the filename and try again.")   
#output:
#Enter the CSV filename (with .csv extension): attendance.csv
#Students with Attendance Below 75%:
#John Doe - 70.0%
#Jane Smith - 65.0%
