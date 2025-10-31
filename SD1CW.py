
"""
****************************************************************************
Additional info
 1. I declare that my work contins no examples of misconduct, such as
 plagiarism, or collusion.
 2. Any code taken from other sources is referenced within my code solution.
 3. Student ID: w2086277
 4. Date: 09/11/2024
****************************************************************************

"""

from graphics import *
import csv
import math
from datetime import datetime



def list_of_junction_times(junction_name): # This user-defined function will return a list of times from a specified junction
    
    list_of_times = []

    for i in range(len(data_list)):

        if data_list[i][0] == f"{junction_name}":  
            list_of_times.append(data_list[i][2])

    return list_of_times

def dict_of_vehicles_per_hour(list_of_times): # This user-defined function will return a dictionary containing the amount of vehicles per hour where hour is the key
    
    dict_vehicles_hour = {}
    
    for i in range(len(list_of_times)):
        
        for hour in range (0,24):
            counter = int() # Counter is reset to 0 for each hour

            for y in range (0,len(list_of_times)):
                hour_str = f"{hour:02}" # Converting the hour used for the for loop into a format that can be used in the following if statement
               
                if list_of_times[y] >= f"{hour_str}:00:00" and list_of_times[y] <= f"{hour_str}:59:59": # If the time is between the hour of the iteration it will add to the counter
                    counter += 1
        
            dict_vehicles_hour[hour_str] = counter # Adds the hour and the value to the dictionary

    return dict_vehicles_hour

def calc_rain_time():

        # This section for caluclating total rain time I assume that it starts raining at the first instance of rain recorded, and ends at the first instance it is not raining

    rain_hours_total = 0
    rain_start_time = None

    """
    # data_list_orderby_time I did not know how to do so I checked https://stackoverflow.com/questions/2100353/sort-csv-by-column (references line 60 only)
    # the only thing copied is the sorted() and key=lambda and it was adapted for my own purpose which was I wanted to sort the datalist by time to calculate rain 
    # accurately which I can further explain if needed the logic behind it
    """
    data_list_orderby_time = sorted(data_list, key=lambda row: row[2]) # lambda is used to create a small, anonymous (unnamed) function in a single line

    timestamp_list = [] # empty list to hold timestamps

    for i in range(len(data_list_orderby_time)):  # list of timestamps from ordered dataset
        timestamp_list.append(data_list_orderby_time[i][2])

    # For this loop there could possibly be redundant code or overcomplicated logic because I kept editing it as I was struggling to get the intended result

    for i in range(len(timestamp_list)): 

        current_timestamp = datetime.strptime(timestamp_list[i], '%H:%M:%S') # Current timestamp the timestamp is the list position also lets me do calculations with datetime

        if ("rain" in data_list_orderby_time[i][5].lower()) and rain_start_time is None: # Meant to check if it has started raining yet
            rain_start_time = current_timestamp # If it has not started raining yet and the value is rain it will make this the start time
            
        elif ("rain" in data_list_orderby_time[i][5].lower()) and rain_start_time is not None: # if it has been raining and it still is just continue the loop
            continue
        
        # This section I was trying to see where I was going wrong with the checking if it has stopped raining so i did and elif and else
        # Which I chose not to adjust as I kept getting semantic errors

        elif rain_start_time is not None: # Intended for this to run when it has started raining and it is not longer raining
            rain_period = (current_timestamp - rain_start_time).seconds / 3600 # Calculate how long it had been raining
            rain_hours_total += rain_period # Add the hours to the total
            rain_start_time = None # Meant to show that is has stopped raining

        else: # same as previous elif
            if i == len(timestamp_list) and ("rain" not in data_list_orderby_time[i][5].lower()):
                rain_period = (current_timestamp - rain_start_time).seconds / 3600
                rain_hours_total += rain_period
                rain_start_time = None
                
    if rain_start_time is not None: # suppose to run if rain continues into the next day 
                end_of_day = datetime.strptime("23:59:59", '%H:%M:%S')  # end of the day at 23:59:59
                rain_period = (end_of_day - rain_start_time).seconds / 3600  # convert seconds to hours
                rain_hours_total += rain_period
                rain_start_time = None


    return(f"{rain_hours_total:.2f}") # returns rain hour total to 2 decimal places

def calctotal_onecon(column_index,condition):
        # Wrote this function after completing coursework to calculate the total when there is only one conditional to check
        counter = 0
        for i in range (0,len(data_list)):
            if data_list[i][column_index] == condition:
                counter += 1
        return (counter)

with open("results.txt", "w") as file:  # Creates text file for storing future results
   pass

while True:

    while True:

        data_list = []   #An empty list to load and hold data from csv file

    # This section asks the user to enter the data of the csv they want to select and breaks out of loops when correct data entered
        
        while True:         
            try:
                csv_day = int(input("Enter the day in the format \'DD\': "))  # Stores csv day entered
                if csv_day < 1 or csv_day > 31:
                    print("Out of range - Values must range from 1 to 31") # Prints if out of range
                
                else: # Adds 0 if the number is less than 10 and then breaks out of while True loop
                    if csv_day < 10:
                        csv_day = '0'+ str(csv_day)
                    break
            except:
                print("Integer required")    # Runs when an integer is not entered

        while True:
            try:
                csv_month = int(input("Enter the month in the format \'MM\': "))  # Stores csv month entered  
                if csv_month < 1 or csv_month > 12:
                    print("Out of range - Values must range from 1 to 12") # Prints if out of range
                    
                else: # Adds 0 if the number is less than 10 and then breaks out of while True loop
                    if csv_month < 10:
                        csv_month = '0'+ str(csv_month)
                    break
            except:
                print("Integer required")   # Runs when an integer is not entered

        while True:
            try:
                csv_year = int(input("Enter the year in the format \'YYYY\': "))   
                if csv_year < 2000 or csv_year > 2024:
                    print("Out of range - Values must range from 2000 to 2024")
                    continue

                else: # Breaks out of loop
                    csv_year = str(csv_year)
                break

            except:
                print("Integer required") # Runs when an integer is not entered

        data_file_required= f"traffic_data{csv_day}{csv_month}{csv_year}.csv" # Stores the csv selected
        


        #Code to load the csv file into dataList
        try:
            with open(data_file_required, 'r') as file:
                csvreader = csv.reader(file)
                header = next(csvreader)
                for row in csvreader:
                    data_list.append(row)
        except:
            print ("Data selected not found")  # Runs is there is not a csv with the data entered 
            continue                                # Programs runs the enter csv data section again

        break # Continues program if a valid CSV is selected

    # This section finds, calculates, and stores the data to information listed in the coursework

    vehicle_total = (len(data_list))                                      # The total number of vehicles passing through all junctions for the selected date

    truck_total = int()                                                   # The total number of trucks passing through all junctions for the selected date
    truck_total = calctotal_onecon(8,"Truck")

    electric_total = int()                                                # The total number of electric vehicles passing through all junctions for the selected date
    electric_total = calctotal_onecon(9,"True")


    two_wheeled_total = int()                                             # The number of “two wheeled” vehicles through all junctions for the date (bikes, motorbike, scooters)
    for i in range (0,len(data_list)):    
        if data_list [i][8] == "Bicycle" or data_list [i][8] == "Motorcycle" or data_list [i][8] == "Scooter" :
            two_wheeled_total += 1


    bus_elmrabbit_north = int()                                           # The total number of busses leaving Elm Avenue/Rabbit Road junction heading north
    for i in range (0,len(data_list)):    
        if data_list [i][0] == "Elm Avenue/Rabbit Road" and data_list [i][4] == "N" and data_list [i][8] == "Buss" :
            bus_elmrabbit_north += 1

    direction_straight = int()                                            # The total number of vehicles passing through both junctions without turning left or right
    for i in range (0,len(data_list)):    
        if data_list [i][3] == data_list [i][4]:
            direction_straight += 1

    truck_percentage = (truck_total/vehicle_total)*100                    # The percentage of all vehicles recorded that are Trucks for the selected date (rounded to an integer)
    truck_percentage_round = (round(truck_percentage))

    bicycle_total = int()                                                 # The average number Bicycles per hour for the selected date (rounded to an integer)
    bicycle_total = calctotal_onecon(8,"Bicycle")        
    bicycle_avg_per_hour = bicycle_total/24
    bicycle_avg_per_hour_rounded = round(bicycle_avg_per_hour)

    over_speed_lmit_total = int()                                         # The total number of vehicles recorded as over the speed limit for the selected date
    for i in range (0,len(data_list)):
        if float(data_list [i][7]) > float(data_list [i][6]):
            over_speed_lmit_total += 1

    vehicles_elmrabbit_total = int()                                      # The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date
    vehicles_elmrabbit_total = calctotal_onecon(0,"Elm Avenue/Rabbit Road")

    vehicles_highwaywestway_total = int()                                 # The total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date
    vehicles_highwaywestway_total = calctotal_onecon(0,"Hanley Highway/Westway")
    
    scooter_elmrabbit_total = int()                                       # The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters (rounded to integer)
    for i in range(0,len(data_list)):
        if data_list [i][8] == "Scooter" and data_list [i][0] == "Elm Avenue/Rabbit Road":
            scooter_elmrabbit_total +=1

    scooter_elmrabbit_percentage =  int((scooter_elmrabbit_total/vehicles_elmrabbit_total) * 100)

    vehicle_highwaywestway_total_peak_time = int()                           # The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway
    highwaywestway_times = list_of_junction_times ("Hanley Highway/Westway") # Using function to get the list of times
    dict_highwaywestway_vehicle_per_hour = dict_of_vehicles_per_hour(highwaywestway_times) # Using function to get a dictionary of vehicles per hour
    vehicle_highwaywestway_total_peak_time = int(max(dict_highwaywestway_vehicle_per_hour.values())) # Highest value in the dictionary


    highwaywestway_peak_times = []                                         # The time or times of the peak (busiest) traffic hour (or hours) on Hanley Highway/Westway in the format Between 18:00 and 19:00. – (note this may be multiple hours).
    highwaywestway_peak_times = [key for key, value in dict_highwaywestway_vehicle_per_hour.items() if value == vehicle_highwaywestway_total_peak_time]

    # This section for caluclating total rain time I assume that it starts raining at the first instance of rain recorded, and ends at the first instance it is not raining
    # I also tried to be more accurate than just saying it was an hour of rain when it is shown to be raining in the csv

    rain_hours_total =  int()                                                 # The total number of hours of rain on the selected date
    rain_hours_total = calc_rain_time()

    # Printing the data 

    print (("*"*30))
    print (f"data file selected is {data_file_required}")
    print (("*"*30))
    print (f"The total number of vehicles recorded for this date is {vehicle_total}\n")
    print (f"The total number of trucks recorded for this date is {truck_total}")
    print (f"The total number of electric vehicles recorded for this date is {electric_total}")
    print (f"The total number of two-wheeled vehicles recorded for this date is {two_wheeled_total}")
    print (f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {bus_elmrabbit_north}")
    print (f"The total number of Vehicles through both junctions not turning left or right is {direction_straight}\n")
    print (f"The percentage of total vehicles recorded that are trucks for this date is {truck_percentage_round}%")
    print (f"The percentage of total Bikes per hour for this date is {bicycle_avg_per_hour_rounded}\n")
    print (f"The total number of Vehicles recorded as over the speed limit for this date is {over_speed_lmit_total}\n")
    print (f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {vehicles_elmrabbit_total}")
    print (f"The total number of vehicles recorded through Hanley Highway/Westway junction is {vehicles_highwaywestway_total}\n")
    print (f"{scooter_elmrabbit_percentage}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.\n")
    print (f"The highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_highwaywestway_total_peak_time}") 
    
    print ("The most vehicles through Hanley Highway/Westway were recorded between", end ='')
    
    for i in range (len(highwaywestway_peak_times)): # There may be multiple peak times, so that is saved in a list and printed depending on how many there is
        
        print(', ', end='')
        next_hour = int(highwaywestway_peak_times[i]) + 1
        print (f"{highwaywestway_peak_times[i]}:00 and {next_hour}:00", end='')

    print (f"\nThe number of hours of rain for this date is {rain_hours_total}\n") # need help

# Outcomes variable storing all the outcomes in a list incase it is needed for future use

    outcomes = [data_file_required, vehicle_total, truck_total, electric_total, two_wheeled_total,
                bus_elmrabbit_north, direction_straight, truck_percentage_round, bicycle_avg_per_hour_rounded,
                over_speed_lmit_total, vehicles_elmrabbit_total, vehicles_elmrabbit_total,
                int(scooter_elmrabbit_percentage), vehicle_highwaywestway_total_peak_time, 
                highwaywestway_peak_times, rain_hours_total]


    with open("results.txt", "a") as file: # Appends the text file with the results from the loop

        # Everything is the same as the print statemnts except print is now file.write and there are \n to make it more readable

        file.write(("*"*30)+"\n\n")
        file.write(f"data file selected is {data_file_required}\n")
        file.write(f"The total number of vehicles recorded for this date is {vehicle_total}\n")
        file.write(f"The total number of trucks recorded for this date is {truck_total}\n")
        file.write(f"The total number of electric vehicles recorded for this date is {electric_total}\n")
        file.write(f"The total number of two-wheeled vehicles recorded for this date is {two_wheeled_total}\n")
        file.write(f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {bus_elmrabbit_north}\n")
        file.write(f"The total number of Vehicles through both junctions not turning left or right is {direction_straight}\n")
        file.write(f"The percentage of total vehicles recorded that are trucks for this date is {truck_percentage_round}%\n")
        file.write(f"The percentage of total Bikes per hour for this date is {bicycle_avg_per_hour_rounded}\n")
        file.write(f"The total number of Vehicles recorded as over the speed limit for this date is {over_speed_lmit_total}\n")
        file.write(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {vehicles_elmrabbit_total}\n")
        file.write(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {vehicles_highwaywestway_total}\n")
        file.write(f"{scooter_elmrabbit_percentage}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.\n")
        file.write(f"The highest number of vehicles in an hour on Hanley Highway/Westway is {vehicle_highwaywestway_total_peak_time}\n")
        
        file.write("The most vehicles through Hanley Highway/Westway were recorded between")
        for i in range (len(highwaywestway_peak_times)):
            file.write(', ')
            next_hour = int(highwaywestway_peak_times[i]) + 1
            file.write(f"{highwaywestway_peak_times[i]}:00 and {next_hour}:00")
        
        file.write(f"\nThe number of hours of rain for this date is {rain_hours_total}\n\n")


    csv_date = f"{csv_day}/{csv_month}/{csv_year}"

    # Creates Window
 
    win = GraphWin(f"Histogram {csv_date}", 1080, 480)
    win.setBackground(color_rgb(254,240,234))

    
    # Creates title of the historgram

    heading =  Text(Point(540, 20), f"Histogram of Vehicle Frequency per Hour ({csv_date})")
    heading.setSize(16)
    heading.setStyle("bold")
    heading.setTextColor("black")
    heading.draw(win)
    
    # Title for x-axis

    histogram_x_axis = Text(Point(535, 465), "Hours 00:00 to 24:00")
    histogram_x_axis.setSize(10)
    histogram_x_axis.setStyle("bold")
    histogram_x_axis.setTextColor(color_rgb(99,102,106))
    histogram_x_axis.draw(win)

    # Draws an actual line for the x-axis

    line_start = Point(60,420)
    line_end = Point (1020, 420)
    line = Line(line_start, line_end)
    line.draw(win)

    # Numbers for hours on x-axis 00 - 24

    for i in range (0, 24): # The loop spaces each number
        histogram_x_values = Text(Point(80+(i*40),440), f"{i:02}")
        histogram_x_values.setSize(8)
        histogram_x_values.setStyle("bold")
        histogram_x_values.setTextColor("black")
        histogram_x_values.draw(win)
        
    # Legend colour followed by title for elm rabbit (light green) and highway westway (RBG gives Red that I like the look of for this histogram)

    elmrabbit_legend = Rectangle (Point(50, 60), Point(30,40))
    elmrabbit_legend.setFill("light green")
    elmrabbit_legend.draw(win)

    elmrabbit_legend_title = Text(Point(135,51), "Elm Avenue/Rabbit Road")
    elmrabbit_legend_title.setSize(10)
    elmrabbit_legend_title.setStyle("bold")
    elmrabbit_legend_title.setTextColor(color_rgb(99,102,106))
    elmrabbit_legend_title.draw(win)

    highwaywestway_legend = Rectangle (Point(50, 65), Point(30,85))
    highwaywestway_legend.setFill(color_rgb(255,114,118))
    highwaywestway_legend.draw(win)

    highwaywestway_legend_title = Text(Point(138,76), "Hanley Highway/Westway")
    highwaywestway_legend_title.setSize(10)
    highwaywestway_legend_title.setStyle("bold")
    highwaywestway_legend_title.setTextColor(color_rgb(99,102,106))
    highwaywestway_legend_title.draw(win)

    # This function to get the list of times and then dictionary where hours is the key and the vehicles per hour is the value
    # Highwaywestway already has this data in a variable from an earlier question

    elmrabbit_times = list_of_junction_times ("Elm Avenue/Rabbit Road")
    dict_elmrabbit_vehicle_per_hour = dict_of_vehicles_per_hour(elmrabbit_times)

    # Making it so that the highest bar will not go out of a certain area on the window

    max_height_list = [max(dict_elmrabbit_vehicle_per_hour.values()), max(dict_highwaywestway_vehicle_per_hour.values())]
    max_height = max(max_height_list)

    if max_height == 0:
        max_height = 1
    
    # All data will be scaled to fit within this area

    histogram_height_area = 300
    scale_factor = histogram_height_area / max_height

    # Elm/Rabbit bar data

    for i in range (0,24):
        
        # Calculates the height based on the value of the index of the loop 00-24 and then draws

        bar_height = dict_elmrabbit_vehicle_per_hour[f"{i:02}"]
        scaled_height = bar_height * scale_factor


        # I used trial and error to get the desired result just adjusting the x and y values

        x1= 65 + (i*40) #spacing
        y1= 420 - (scaled_height)
        x2= x1 + 15 #width
        y2= 420
        
        elmrabbit_bar = Rectangle (Point(x1,y1), Point(x2,y2))
        elmrabbit_bar.setFill("light green")
        elmrabbit_bar.draw(win)

        elmrabbit_value = Text(Point(x1+7, y1-6), f"{bar_height}")
        elmrabbit_value.setSize(8)
        elmrabbit_value.setStyle("bold")
        elmrabbit_value.setTextColor("green")
        elmrabbit_value.draw(win)
        
    # Highway/Westway bar data

    for i in range (0,24):

        # Calculates the height based on the value of the index of the loop 00-24 and then draws

        bar_height = dict_highwaywestway_vehicle_per_hour[f"{i:02}"]
        scaled_height = bar_height * scale_factor

        
        x1= 80 + (i*40) #spacing
        y1= 420 - (scaled_height)
        x2= x1 + 15 #width
        y2= 420
        
        highwaywestway_bar = Rectangle (Point(x1,y1), Point(x2,y2))
        highwaywestway_bar.setFill(color_rgb(255,114,118))
        highwaywestway_bar.draw(win)

        elmrabbit_value = Text(Point(x1+8, y1-6), f"{bar_height}")
        elmrabbit_value.setSize(8)
        elmrabbit_value.setStyle("bold")
        elmrabbit_value.setTextColor(color_rgb(255,100,106))
        elmrabbit_value.draw(win)  
    
    # Loops back to data file selection if the user wants to use another data set


    while True:
            
        load_new_dataset = input("Do you want to select a data file for a different date? Y/N: ")
        if load_new_dataset.lower() == 'n':
            break 
        elif load_new_dataset.lower() == 'y':
            break
        else:
            print ("Please enter \"Y\" for Yes or \"N\" for No")

    if load_new_dataset.lower() == 'n':
        break  # If the user does not want to load another data set it breaks out of the entire loop 

file.close()
print ("\nEnd of Program")



