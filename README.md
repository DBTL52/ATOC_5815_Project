# ATOC\_5815\_Project

Decker Lazzeri's Repository for ATOC 5815 Project for Fall 2026

How to navigate:
At the bottom of ProjectMain.py has a "if __name__ == '__main__':" where you can comment/uncomment out the two different functions to get the plots from the report. All of the functions/moduels made are located in the functions folder.

Required conda packages:
    - numpy
    - pyproj
    - matplotlib.pyplot
    - os
    - pandas

.py files in functions with descriptions
    - compute_azerange.py
        This is a file with multiple functions but the one used mainly is compute_azelrange which gives you the elevation, azmuth, and range of a satillite given a user position.
    - corrections.py
        This file contains all the atmosphereic correction functions used in this project.
    - eph2pvt2025.py
        Based on MATLAB function made by Ben K. Bradley on 07/19/2009 that Calculates GPS satellite position, velocity, and clock correction from a broadcast ephemeris array.
    - gptime.py
        Converts pandas time into GPS week number and Time of Week [TOW]
    - mean2eccentric.py
        Based on MATLAB function made by Ben K. Bradley used to solve Kepler's equation for eccentric anomaly given mean anomaly.
    - read_clean_GPSbroadcast.py
        Reads an IGS GPS Broadcast Ephemeris file for all GPS satellites and constructs an array of all ephemeris values. Each row is a new entry in the broadcast file (most likely multiple entries per PRN)
    - vecAnalysis.py
        Old function that was made for a different end goal. Is not used in the project

