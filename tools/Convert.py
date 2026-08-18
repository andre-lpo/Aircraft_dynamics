import numpy as np

def body_to_ned(u, v, w, phi, theta, psi):

    cphi = np.cos(phi)
    sphi = np.sin(phi)

    ctheta = np.cos(theta)
    stheta = np.sin(theta)

    cpsi = np.cos(psi)
    spsi = np.sin(psi)

    VN = (
        u * ctheta * cpsi
        + v * (sphi * stheta * cpsi - cphi * spsi)
        + w * (cphi * stheta * cpsi + sphi * spsi)
    )

    VE = (
        u * ctheta * spsi
        + v * (sphi * stheta * spsi + cphi * cpsi)
        + w * (cphi * stheta * spsi - sphi * cpsi)
    )

    VD = (
        -u * stheta
        + v * sphi * ctheta
        + w * cphi * ctheta
    )

    return VN, VE, VD