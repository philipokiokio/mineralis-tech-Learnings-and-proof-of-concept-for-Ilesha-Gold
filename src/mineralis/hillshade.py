import numpy as np


def hillshade(dem, azimuth: int = 315, altitude: int = 45):
    # convert degrees to radians
    az = np.deg2rad(360.0 - azimuth + 90.0)
    alt = np.deg2rad(altitude)

    # get gradients
    dy, dx = np.gradient(dem)
    # get the slope
    slope = np.pi / 2.0 - np.arctan(np.sqrt(dx * dx + dy * dy))

    aspect = np.arctan2(-dx, dy)
    shaded = np.sin(alt) * np.sin(slope) + np.cos(alt) * np.cos(slope) * np.cos(
        az - aspect
    )

    return shaded


def multidirectional_hillshade(
    dem, azimuths: list[int] = [45, 90, 315, 360], altitude: int = 45
):
    """
    Compute a multidirectional hillshade by averaging hillshades from multiple azimuths.

    Parameters:
    dem (numpy.ndarray): Digital Elevation Model (DEM) as a 2D array.
    azimuths (list[int]): List of azimuth angles in degrees for hillshade computation.
    altitude (int): Altitude angle in degrees for hillshade computation.

    Returns:
    numpy.ndarray: Multidirectional hillshade as a 2D array.
    """
    # Stack hillshades for each azimuth
    stack = np.dstack(
        [hillshade(dem, azimuth=az, altitude=altitude) for az in azimuths]
    )

    # Average the stacked hillshades to create a multidirectional effect
    hs_multi = np.nanmean(stack, axis=2)

    return hs_multi
