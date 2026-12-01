import pandas as pd
import numpy as np

def ionospherePointAdjust(satECEF,userECEF,ionoCorrection):
    # Calculate the transformation matrix (C)
    userlla = ecef2lla(userECEF)
    C = ECEF2ENU(userlla[0],userlla[1])

    # Transform from sepearate ECEF to combined ENU from user to sat
    ENU = C @ (satECEF - userECEF)