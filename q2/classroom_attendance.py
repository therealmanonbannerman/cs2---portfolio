print("Classroom Attendance")

attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]

for i in range(len(attendance)):
  print("Student", i + 1, ":", attendance[i])

present = attendance.count("Present")
absent = attendance.count("Absent")
total = len(attendance)


print("\nAttendance Summary")
print("Total students:", total)
print("Present:", present)
print("Absent:", absent)

# I used the variable attendacne to create a list containing 4 presents and 2 absents. 
# Then I used the variable i to descirbe the range. The range is the length of the attendance. I used a for loop for this. 
# After that, I printed "Student", i the range of len attendance, i + 1, ":", attendance[i]. Meaning the index of i and everytime the loop happens again, it +1.
# After that, I used .count and the variable attendance and counted the number of present and absents. I used these for the variable presents qnd absents
# After that, I used the variable total, described by the length of the attendance. 
# Finally, I printed the Attendance Summary, The total number of students, and the number of presents and absents.
