# r = read, w = write, a = append, r+ = Read and Write


employee_file = open("employee.txt", "w")
employee_file = open("index.html", "w")

employee_file.write("<p>This is HTML code buddy!</p>")
# employee_file.write(input("\nEnter new Entry: "))



employee_file.close()
