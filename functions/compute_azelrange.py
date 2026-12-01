import pandas as pd
import numpy as np
import pyproj

def ecef2lla(ECEF):
    """Convert ECEF (meters) to Latitude, Longitude, Altitude (degrees, degrees, meters)."""
    ecef_crs = pyproj.CRS.from_epsg(4978)
    lla_crs = pyproj.CRS.from_epsg(4326)
    transformer = pyproj.Transformer.from_crs(ecef_crs, lla_crs, always_xy=True)
    lon, lat, alt = transformer.transform(ECEF[0], ECEF[1], ECEF[2])

    # Outputs
    return lat, lon, alt

def ECEF2ENU(ref_lan_deg,ref_lon_deg):
    # Find C1 (Lat)
    C1 = np.array([[1,0,0],[0,np.cos(np.radians(90-ref_lan_deg)),np.sin(np.radians(90-ref_lan_deg))],[0,-np.sin(np.radians(90-ref_lan_deg)),np.cos(np.radians(90-ref_lan_deg))]])

    # Find C3 (Lon)
    C3 = np.array([[np.cos(np.array(90+ref_lon_deg)),np.sin(np.array(90+ref_lon_deg)),0],[-np.sin(np.array(90+ref_lon_deg)),np.cos(np.array(90+ref_lon_deg)),0],[0,0,1]])

    # Put it all together
    C_ECEF2ENU = C1*C3

    # Ouputs
    return C_ECEF2ENU

def compute_azelrange(userECEF,satECEF):
    # Preallocation
    AZ = []
    EL = []
    RANGE = []

    # Main Calculations
    for idx in range(len(satECEF[:,0])):
        # Calculate the transformation matrix (C)
        userlla = ecef2lla(userECEF)
        print(userlla)
        C = ECEF2ENU(userlla[0],userlla[1])

        # Transform from sepearate ECEF to combined ENU from user to sat
        ENU = C @ (satECEF[idx,:] - userECEF)

        # Compute Azmith Elevation and Range
        RANGE.append(np.linalg.norm(ENU))
        EL.append(np.rad2deg(np.asin(ENU[2]/(np.linalg.norm(ENU)))))

        # Quadrant check (AZ [0,360])
        if np.rad2deg(np.atan2(ENU[0],ENU[1])) > 0:
            AZ.append(np.rad2deg(np.atan2(ENU[0],ENU[1])))
        else:
            AZ.append(np.rad2deg(np.atan2(ENU[0],ENU[1])) + 360)

    # Outputs
    return AZ,EL,RANGE

