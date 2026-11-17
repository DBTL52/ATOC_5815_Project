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
    n = int(14) # Assigned PRN number
    # Use my function to read RINEX file
    data, hdr = read_obs("dat/NIST00USA_R_20252230000_01D_30S_MO.rnx")
    # Define GPS sat type
    gps = data["GPS"]
    # Define that we want PRN 13's C1C data
    c1c_g = gps.loc[gps["SatelliteID"] == n, ["Time", "C1C"]]

    # Ephemeris Read Progress------------------------------------
    gps_ephem, _ = read_clean_GPSbroadcast('dat/brdc2230.25n')
    print(c1c_g["Time"])
    wn, tow = gpstime(c1c_g["Time"])
    wn = wn.reshape(-1,1)
    tow = tow.reshape(-1,1)
    wn_tow = np.hstack([wn,tow])
    
    _, satECEF, _, _, _, _ = eph2pvt(gps_ephem, wn_tow, 13)

    # Plot C1C Pseudorange
    plt.close("all")
    plt.figure()
    plt.plot(c1c_g["Time"],c1c_g["C1C"])
    plt.xlabel("Time")
    plt.ylabel("C1C Psudorange [m]")
    plt.title("PRN "+str(n))

    # Plot ECEF Ephemeris data
    fig, ax = plt.subplots(3,1)
    ax[0].plot(c1c_g["Time"],satECEF[:,0])
    ax[0].set_title("X")
    ax[0].set_ylabel("meters")

    ax[1].plot(c1c_g["Time"],satECEF[:,1])
    ax[1].set_title("Y")
    ax[1].set_ylabel("meters")

    ax[2].plot(c1c_g["Time"],satECEF[:,2])
    ax[2].set_title("Z")
    ax[2].set_ylabel("meters")

    fig.supxlabel("Time")
    fig.suptitle("ECEF Location for Satillite PRN "+str(n))
    fig.tight_layout()

    plt.show()

if __name__ == '__main__':
    Project_Progress1()