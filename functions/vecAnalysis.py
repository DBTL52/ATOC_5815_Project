import numpy as np
from functions.compute_azelrange import ecef2lla
from functions.compute_azelrange import ECEF2ENU

def ionosphereAnalysis(satECEF,userECEF,ionocorr,tropocorr):
    # Calculate the transformation matrix (C)
    userlla = ecef2lla(userECEF)
    C = ECEF2ENU(userlla[0],userlla[1])

    # Transform from sepearate ECEF to combined ENU from user to sat
    ENU = C @ (satECEF - userECEF)

    # Make the unit vector
    uHat = ENU / np.linalg.norm(ENU)

    # Find the vertical component of the ionosphere corrrection
    ionovec = ionocorr * uHat
    ionoUp = ionovec[2]

    # Find the vertical component of the troposphere corrrection
    tropovec = tropocorr * uHat
    tropoUp = tropovec[2]

    # Find the location of the correction (ionosphere -> 48 to 965 km)
    # Average -> (506.5 km)
    mag = 506.5 / uHat[2]
    ENUpoint = uHat * mag

    # Get the ECEF vector for the point of interest
    ECEFpoint = np.linalg.solve(C, ENUpoint)
    ECEFpoint = ECEFpoint + userECEF

    # Get lla coords
    pointlla = ecef2lla(ECEFpoint)

    # Outputs
    return ionoUp, topoUp, pointlla