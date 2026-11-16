# -*- coding: utf-8 -*-
"""
Module Name: ProjectMain.py
Author: Decker Lazzeri
Description: The main script for ATOC 5815 Project
"""
__author__ = "Decker Lazzeri"



def Project_Progress1():
    import matplotlib.pyplot as plt
    import numpy as np
    from functions.rinexread import read_obs
    from functions.read_clean_GPSbroadcast import read_clean_GPSbroadcast
    from functions.eph2pvt2025 import eph2pvt
    from functions.gpstime import gpstime

    # RINEX Read Progress------------------------------------
    # Use my function to read RINEX file
    data, hdr = read_obs("dat/NIST00USA_R_20252230000_01D_30S_MO.rnx")
    # Define GPS sat type
    gps = data["GPS"]
    # Define that we want PRN 13's C1C data
    c1c_g13 = gps.loc[gps["SatelliteID"] == 13, ["Time", "C1C"]]

    # Ephemeris Read Progress------------------------------------
    gps_ephem, _ = read_clean_GPSbroadcast('dat/brdc2230.25n')
    wn, tow = gpstime(c1c_g13["Time"])
    _, satECEF, _, _, _, _ = eph2pvt(gps_ephem, np.hstack((wn,tow)), 13)

    # Plot C1C Pseudorange
    plt.close("all")
    plt.figure()
    plt.plot(c1c_g13["Time"],c1c_g13["C1C"])
    plt.xlabel("Time")
    plt.ylabel("C1C Psudorange [m]")
    plt.title("PRN 13")
    plt.show()

    # Plot ECEF Ephemeris data
    plt.figure()
    ax = plt.subplot(3,1,1)
    plt.plot(satECEF[:,0])

    ax = plt.subplot(3,1,2)
    plt.plot(satECEF[:,1])

    ax = plt.subplot(3,1,3)
    plt.plot(satECEF[:,2])

    plt.show()

if __name__ == '__main__':
    Project_Progress1()