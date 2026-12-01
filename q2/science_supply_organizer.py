print("Science Club Supply Organizer")

supplies = ["Glue", "Scissors", "Paper"]

print("Original Supplies:")
print(supplies)

supplies.append("Tape")
print("Added Tape:")
print(supplies)

supplies.insert(1, "Markers")
print("Inserted Markers:")
print(supplies)

print("Total Supplies:", len(supplies))

# I first created a list using the variable supplies containing the items glue, scissors, and paper.
# After that, I showed the original supplies first. Then I used .append to add tape to add it at the end of the list. I then showed the list again.
# After that, I used .insert to add markers on index 1. Then I showed the list of final things to bring.
# Finally, to show the total supplies, I used the length of the variable supplies which counts the number of items in the list.
