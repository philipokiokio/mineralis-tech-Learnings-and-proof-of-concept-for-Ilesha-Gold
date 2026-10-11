import numpy as np
import rasterio


def load_tif(data_location: str):

    with rasterio.open(data_location) as src:
        dem = src.read(1).astype("float32")

        nodata = src.nodata
        bounds = src.bounds

        # mask nodata (SRTM often uses -32768 for gaps)
        if nodata is not None:
            dem[dem == nodata] = np.nan

    return dem, bounds
