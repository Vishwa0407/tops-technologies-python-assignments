'''
1. <p>Create a file named 'cricket_innings.py' with a list `overs` holding the runs scored in each of 20 overs by a fictional team, 'Sabarmati Strikers', with every value between 0 and 22. Use a for loop directly on the list to calculate and print the total score and the number of overs in which 10 or more runs were scored.</p>
2. <p>Extend 'cricket_innings.py' to loop with `range(len(overs))` and print 'Over N: runs' for every over, with N starting at 1. Then print the over number with the highest runs and the over number with the lowest runs; for a tie, report the first one. Constraint: Do not use `max()`, `min()`, `sum()` or `enumerate()`; use a loop and indexing.</p>
3. <p>Add a list `cumulative` to 'cricket_innings.py' that holds the running total after each over, built with a loop over `range(len(overs))` and `append()`. Print each over's running total next to its runs. Hint: For index `i` above 0, the running total is `cumulative[i - 1] + overs[i]`; the first over is just `overs[0]`.</p>
4. <p>Finish 'cricket_innings.py' by printing the over number in which the running total first reached 50, 100 and 150, or 'not reached' when it never did. Run the program for your 20-over list and for a second list of only 8 overs, so that it works with any list length. Paste both outputs as a comment at the end of the file. Hint: Use `len(overs)` instead of the number 20.</p>

'''

#1. <p>Create a file named 'cricket_innings.py' with a list `overs` holding the runs scored in each of 20 overs by a fictional team, 'Sabarmati Strikers', with every value between 0 and 22. Use a for loop directly on the list to calculate and print the total score and the number of overs in which 10 or more runs were scored.</p>

team_name = "Sabarmati Strikers"

overs = [
    8, 12, 6, 15, 4,
    10, 18, 7, 11, 5,
    14, 9, 20, 6, 13,
    8, 16, 3, 12, 7
]
total_score = 0 
high_scoring_overs = 0

for runs in overs:

    total_score = total_score + runs

    if runs >= 10:
        high_scoring_overs += 1

print("Team: ", team_name)
print("Total Score: ", total_score)
print("Number of overs with 10 or more runs: ", high_scoring_overs)

# 2. <p>Extend 'cricket_innings.py' to loop with `range(len(overs))` and print 'Over N: runs' for every over, with N starting at 1. Then print the over number with the highest runs and the over number with the lowest runs; for a tie, report the first one. Constraint: Do not use `max()`, `min()`, `sum()` or `enumerate()`; use a loop and indexing.</p>

highest_runs = overs[0]
lowest_runs = overs[0]

highest_over = 1
lowest_over = 1

print("\nOver Details :")

for i in range(len(overs)):
    print("Over", i + 1 , ":" , overs[i])

    if(overs[i]>highest_runs):
        highest_runs = overs[i]
        highest_over = i + 1

    if overs[i] < lowest_runs:
        lowest_runs = overs[i]
        lowest_over = i + 1

print("\nHighest Runs : ", highest_runs)
print("Highest Scroring Over : ", highest_over)

print("\nLowest Runs : ", lowest_runs)
print("Lowest Scoring Over : ", lowest_over)

#3. <p>Add a list `cumulative` to 'cricket_innings.py' that holds the running total after each over, built with a loop over `range(len(overs))` and `append()`. Print each over's running total next to its runs. Hint: For index `i` above 0, the running total is `cumulative[i - 1] + overs[i]`; the first over is just `overs[0]`.</p>

cumulative = []

for i in range(len(overs)):
    if i == 0:
        cumulative.append(overs[i])
    else:
        cumulative.append(cumulative[i - 1] + overs[i])
print("\nRunning Total:")

for i in range(len(overs)):
    print("over",i+1,"Runs : ",overs[i],"Running Total: ",cumulative[i])

# 4. <p>Finish 'cricket_innings.py' by printing the over number in which the running total first reached 50, 100 and 150, or 'not reached' when it never did. Run the program for your 20-over list and for a second list of only 8 overs, so that it works with any list length. Paste both outputs as a comment at the end of the file. Hint: Use `len(overs)` instead of the number 20.</p>

def check_milestones(overs):

    cumulative = []

    # Calculate running totals

    for i in range(len(overs)):

        if i == 0:
            cumulative.append(overs[i])

        else:
            cumulative.append(cumulative[i - 1] + overs[i])

    # Milestone targets

    targets = [50, 100, 150]

    reached = [False, False, False]

    over_numbers = [0, 0, 0]

    # Check when each milestone is reached

    for i in range(len(cumulative)):

        for j in range(len(targets)):

            if cumulative[i] >= targets[j] and reached[j] == False:

                reached[j] = True
                over_numbers[j] = i + 1

    # Display results

    for j in range(len(targets)):

        if reached[j] == True:
            print(targets[j], "runs reached in Over", over_numbers[j])

        else:
            print(targets[j], "runs: not reached")


print("\n===== 20 OVER INNINGS =====")

check_milestones(overs)


# Second innings with only 8 overs

short_overs = [8, 12, 6, 15, 4, 10, 18, 7]

print("\n===== 8 OVER INNINGS =====")

check_milestones(short_overs)