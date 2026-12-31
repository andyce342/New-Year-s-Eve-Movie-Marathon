# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
# Level 1): Create a for-loop with a if-loop embedded so that the function can loop through the chart and add the coordinate of each "O".
# I need to figure out how to return the each value back to the empty list as the function runs and a built-in method that gives the x and y value of the opened seat. 

from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart): #defines a function named open_seats. chart is the input which is map of which seat is open or not.                           
    open_seat = [];  #an empty list to collect the open seats
    for y, row in enumerate(chart, start=1): #this goes through each row in term of their y values for the current seat; gives which row the seat is basically
        for x, col in enumerate(row,start=1): #this goes through each spot in term of their x values for the current seat; gives which spot the seat is basically
            if col == "O":  #checks if the current seat that it looping through is open(O) or close(x), if it is closed it skips it. 
                open_seat.append((y,x)) #add the open seat coordinate to the empty list and keeps adding for each O
    return open_seat #hands the finished list back 

# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    return None


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    return None


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
