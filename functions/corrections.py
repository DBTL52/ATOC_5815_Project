import numpy as np

def ionocorr(pr1,pr2,f1=1575.42E6,f2=1227.6E6):
    # Preallocation
    PRIF = []
    iono = []
    for idx in range(len(pr1)):
        # Ionosphere Free combination calculation
        PRIF.append(( (f1**2)/(f1**2 - f2**2) ) * pr1[idx] - ( (f2**2)/(f1**2 - f2**2) ) * pr2[idx])

        # Ionosphere Correction
        iono.append( ((f2**2)/(f1**2 - f2**2) ) * (pr2[idx] - pr1[idx]))
            
    # Outputs
    return PRIF, iono

def tropomodel(elevation, zd = 1.8, zw = 0.2):
    # Make elevation from degrees to radians
    rad_el = np.radians(elevation)

    # Calculate md
    tangentPart = 0.00143/(np.tan(rad_el) + 0.0445)
    md = 1/(np.sin(rad_el) + tangentPart)

    # Calc mw
    tangentPart = 0.00035/(np.tan(rad_el) + 0.0017);
    mw = 1/(np.sin(rad_el) + tangentPart);

    # Calc tropo effect
    tropo = zd * md + zw * mw

    # Output
    return tropo
