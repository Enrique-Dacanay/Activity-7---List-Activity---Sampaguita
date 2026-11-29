scores = []

for i in range(1, 6):
    score = int(input(f"Enter score {i}:"))
    scores.append(score)
print("Original scores:", scores)
new_scores = scores.copy()
print("Backup successfully created.")
choice = int(input("Enter choice:"))
while choice != 12:
    if choice == 1:
        print("Score:", new_scores)
    elif choice == 2:
        score = int(input("Enter score to add:"))
        while score < 0 or score > 10:
            print("Invalid score!")
            score = int(input("Enter score to add:"))
        new_scores.append(score)
        print("Updated score:", new_scores)
    elif choice == 3:
        score = int(input("Enter score to add:"))
        while score < 0 or score > 10:
            print("Invalid score!")
            score = int(input("Enter score to add:"))
        index = int(input("Enter index to add:"))
        new_scores.insert(index, score)
        print("Updated score:", new_scores)
    elif choice == 4:
        score = int(input("Enter score to remove:"))
        while score < 0 or score > 10:
            print("Invalid score!")
            score = int(input("Enter score to remove:"))
        new_scores.remove(score)
        print("Updated score:", new_scores)
    elif choice == 5:
        last = new_scores.pop()
        print("Score removed:", last)
        print("Updated score:", new_scores)
    elif choice == 6:
        score = int(input("Enter score to search:"))
        while score < 0 or score > 10:
            print("Invalid score!")
            score = int(input("Enter score to search:"))
        count = new_scores.count(score)
        index = new_scores.index(score)
        print("Number of Occurrences:", count)
        print("First Index:", index)
    elif choice == 7:
        print("===== SCORE STATISTICS ====")
        print("Score:", new_scores)
        print("Number of Scores:", len(new_scores))
        print("Total Score:", sum(new_scores))
        average = sum(scores) / len(new_scores)
        print(f"Average Score:{average:.2f}")
        print("Highest Score:", max(new_scores))
        print("Lowest Score:", min(new_scores))
    elif choice == 8:
        print("[A] Ascending")
        print("[D] Descending")
        sort = input("Enter sorting order: ")
        while sort != "A" and sort != "D":
            print("Invalid sorting order!")
            sort = input("Enter sorting order: ")
        if sort == "A":
            new_scores.sort()
        else:
            new_scores.sort(reverse=True)
        print("Updated score:", new_scores)
    elif choice == 9:
        new_scores.reverse()
        print("Scores reversed:", new_scores)
    elif choice == 10:
        new_scores.clear()
        print("Scores cleared:", new_scores)
    else:
        new_scores = scores
        print("Original scores successfully restored.")
        print("Current Scores:", new_scores)
    choice = int(input("Enter choice:"))
print("Thank you for using the system!")







