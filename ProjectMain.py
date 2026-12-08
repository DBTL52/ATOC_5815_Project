# -*- coding: utf-8 -*-
"""
Module Name: ProjectMain.py
Author: Decker Lazzeri
Description: The main script for ATOC 5815 Project
"""
__author__ = "Decker Lazzeri"

def HistogramFun(elev_mask_deg = 10):
    import matplotlib.pyplot as plt
    import numpy as np
    from functions.rinexread import read_obs
    from functions.read_clean_GPSbroadcast import read_clean_GPSbroadcast
    from functions.eph2pvt2025 import eph2pvt
    from functions.gpstime import gpstime
    from functions.compute_azelrange import compute_azelrange
    from functions.corrections import tropomodel
    from functions.corrections import ionocorr

    # Make NIST ECEF location
    NISTECEF = np.array([-1288398.567,-4721696.932,4078625.350])

    # Use my function to read RINEX file
    print('Reading File')
    data, hdr = read_obs("dat/NIST00USA_R_20252230000_01D_30S_MO.rnx")
    print('Completed Reading File')
    # Define GPS sat type
    gps = data["GPS"]

    # Get the PRN Numbers for GPS
    PRNs = gps["SatelliteID"].unique()
    PRNs = np.sort(PRNs)

    data, hdr = read_obs("dat/NIST00USA_R_20252230000_01D_30S_MO.rnx")
    gps_ephem, _ = read_clean_GPSbroadcast("dat/brdc2230.25n")   # read once

    diff_raw, diff_corr = [], []
    print("Conducting Analysis")
    for idx in range(len(PRNs)):
        # Save the current PRN
        n = PRNs[idx]
        
        # Single brackets + dropna: only epochs with both observables present
        sat = gps.loc[gps["SatelliteID"] == n, ["Time", "C1C", "C2L"]]
        if sat.empty:
            continue
        c1c = sat["C1C"].to_numpy()
        c2l = sat["C2L"].to_numpy()

        wn, tow = gpstime(sat["Time"])
        wn_tow = np.column_stack([wn, tow])

        _, satECEF, _, _, _, _ = eph2pvt(gps_ephem, wn_tow, n)
        AZ, EL, RANGEs = compute_azelrange(NISTECEF, satECEF)
        EL = np.asarray(EL).ravel()
        RANGEs = np.asarray(RANGEs).ravel()

        tropo = np.asarray(tropomodel(EL)).ravel()
        PRIF, iono = ionocorr(c1c, c2l)
        PRIF = np.asarray(PRIF).ravel()

        keep = EL > elev_mask_deg            # drop low-elevation outliers
        diff_raw.append((c1c - RANGEs)[keep])
        diff_corr.append((PRIF - tropo - RANGEs)[keep])
    print("Finished Analysis")

    diff_raw = np.concatenate(diff_raw)
    diff_corr = np.concatenate(diff_corr)

    BinsNum = 8
    plt.figure()
    plt.hist(diff_raw, bins=BinsNum, histtype="step", label="C1C - range")
    plt.xlabel("Difference [m]")
    plt.title("Psudorange and Expected Range Difference")
    plt.legend()

    plt.figure()
    plt.hist(diff_raw, bins=BinsNum, histtype="step", label="C1C - range")
    plt.hist(diff_corr, bins=BinsNum, histtype="step", label="corrected")
    plt.xlabel("Difference [m]")
    plt.title("Psudorange and Expected Range Difference")
    plt.legend()

    plt.figure()
    plt.hist(diff_corr, bins=BinsNum, histtype="step", label="corrected")
    plt.xlabel("Difference [m]")
    plt.title("Psudorange and Expected Range Difference")
    plt.legend()
    plt.show()


    

def Project_Progress1(n = 13):
    import matplotlib.pyplot as plt
    import numpy as np
    from functions.rinexread import read_obs
    from functions.read_clean_GPSbroadcast import read_clean_GPSbroadcast
    from functions.eph2pvt2025 import eph2pvt
    from functions.gpstime import gpstime
    from functions.compute_azelrange import compute_azelrange
    from functions.corrections import tropomodel
    from functions.corrections import ionocorr

    # RINEX Read Progress------------------------------------
    # Use my function to read RINEX file
    data, hdr = read_obs("dat/NIST00USA_R_20252230000_01D_30S_MO.rnx")
    # Define GPS sat type
    gps = data["GPS"]
    # Define that we want PRN 13's C1C data
    c1c_g = gps.loc[gps["SatelliteID"] == n, ["Time", "C1C"]]
    c2l_g = gps.loc[gps["SatelliteID"] == n, ["C2L"]]

    # Ephemeris Read Progress------------------------------------
    gps_ephem, _ = read_clean_GPSbroadcast('dat/brdc2230.25n')
    wn, tow = gpstime(c1c_g["Time"])
    wn = wn.reshape(-1,1)
    tow = tow.reshape(-1,1)
    wn_tow = np.hstack([wn,tow])
    
    _, satECEF, _, _, _, _ = eph2pvt(gps_ephem, wn_tow, n)

    [AZ,EL,RANGE] = compute_azelrange(np.array([-1288398.567,-4721696.932,4078625.350]),satECEF)

    tropo = tropomodel(EL)

    PRIF, iono = ionocorr(np.array(c1c_g["C1C"]),np.array(c2l_g))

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

    # Plot Range and Elevation
    fig, ax = plt.subplots(2,1)
    ax[0].plot(c1c_g["Time"],RANGE)
    ax[0].set_title("Range")
    ax[0].set_ylabel("meters")

    ax[1].plot(c1c_g["Time"],EL)
    ax[1].set_title("Elevation")
    ax[1].set_ylabel("meters")

    fig.supxlabel("Time")
    fig.suptitle("Range and Elevation for Satillite PRN "+str(n))
    fig.tight_layout()

    # Plot Troposphere Correction
    plt.figure()
    plt.plot(c1c_g["Time"],tropo)
    plt.xlabel("Time")
    plt.ylabel("Correction [m]")
    plt.title("PRN "+str(n) + " Troposphere Correction")

    # Plot Ionosphere Correction
    plt.figure()
    plt.plot(c1c_g["Time"],iono)
    plt.xlabel("Time")
    plt.ylabel("Correction [m]")
    plt.title("PRN "+str(n) + " Ionosphere Correction")

    plt.show()

if __name__ == '__main__':
    # PRN to be analysed
    n = 14
    #Project_Progress1(n)
    HistogramFun()