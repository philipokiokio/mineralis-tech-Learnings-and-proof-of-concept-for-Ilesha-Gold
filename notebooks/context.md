
# Converting Notebook to Software Pipeline.

1. Data ingestion: Load SRTM DEM.

2. Hillshade generation: hillshade( dem, azimuth, altitude)

3. Multi-Azimuth generation: [45,90,315, 360]

4. Multidirectional/Composite hillshade: The comparison of every azimuth. [point 3 can be a grid view to give oversight of considerations, and then a single blended image that shows structures of all orientations at once]

5. Linearment Structure Extraction. (In the case of orogenic gold, the structures are linearment)



Findings
* “Structural lineaments were extracted from both topographic (SRTM-derived hillshade) and aeromagnetic data. Topographic extraction (Canny–Hough) captured the regional NE-SW and NW-SE joint sets but under-represented the curvilinear NNE-SSW shear fabric; aeromagnetic interpretation served as the primary structural source, with topographic lineaments providing cross-validation of the secondary sets.”