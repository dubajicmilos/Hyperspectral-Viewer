# TRPL Viewer

Open and inspect existing time-resolved photoluminescence and hyperspectral HDF5 files on Windows and macOS. The viewers read measurement files and save exports such as CSV curves, plots, and regions separately.

## Install and update

Pick the download for your computer from the [latest GitHub release](https://github.com/dubajicmilos/Hyperspectral-Viewer/releases/latest). Each download includes Python and the viewing libraries.

| Computer | Download |
| --- | --- |
| Windows x64 | `TRPL-Viewer-Setup-<version>-win-x64.exe` |
| Mac with Apple Silicon (M-series) | `TRPL-Viewer-<version>-macos-arm64.zip` |
| Mac with Intel | `TRPL-Viewer-<version>-macos-x86_64.zip` |

On Windows, run the installer and open **TRPL Viewer** from the Start menu. On macOS, unzip the download, move **TRPL Viewer.app** to **Applications**, and open it. The macOS builds target macOS 15 and use ad-hoc signing. If macOS blocks the first launch, follow [Apple's instructions for opening an app you trust](https://support.apple.com/en-us/102445).

Use **Help → Check for updates** to check for newer releases. Upgrade by running the newer Windows installer or replacing the macOS app. Viewing local files works offline.

![TRPL Viewer launcher with buttons for broadband TRPL, 4D TRPL, cube overlay, and hyperspectral comparison](docs/screenshots/launcher.jpg)

## Broadband TRPL

1. Choose **Broadband TRPL** and open a raw, corrected, or stitched broadband `.h5` file.
2. Choose **Rectangle** and drag over the map to plot a region's decay. The table shows its decay times. Click the decay curve to display the nearest measured frame.
3. Use **Compare…** to overlay a second run with the same image dimensions. Use **Export CSV…** to save the curves.

Use **Full field** to add the whole-image decay and **Hover probe** to preview a decay as you move over the map. Both are off when a viewer window opens.

![Broadband TRPL with a selected rectangle, its decay, and differential lifetime versus relative QFLS](docs/screenshots/broadband-trpl.jpg)

## 4D TRPL

1. Choose **4D TRPL** and open a raw or rectified 4D `.h5` file. For raw files, use **File → Choose IMA XML…** if you need to supply wavelength calibration.
2. Use the **wavelength** and **gate delay** sliders to browse the stack. Click the spectrum to choose a wavelength, or click the decay to choose a delay. The shaded band in the spectrum is the wavelength range used for the decay.
3. Draw a region on the image to plot its spectrum and decay. Under **Curves**, use **Full field** to add the whole-image spectrum and decay or **Hover probe** to preview the area under the pointer. Both are off when a viewer window opens.

![4D TRPL showing the image, spectrum at the selected delay, and decay for the shaded wavelength band](docs/screenshots/four-d-trpl.jpg)

### Zoom and inspect TRPL graphs

Scroll over a graph to zoom. Hold **Shift** to zoom horizontally or **Ctrl** to zoom vertically. The hand tool pans, and the magnifier lets you drag out a zoom box. Pick a plot in the menu below the graphs and use **Graph only** to fill the plot area. **Reset zoom** restores the full range. Hover near a measured point to read its values.

## Cube overlay

1. Choose **Cube overlay** and use **Add cubes…** or drag `.h5` files into the window.
2. Select a cube and click **Set reference** to choose the common image frame. Use **Align to reference** to register the other cubes when needed.
3. Click a point on the image or use **Add ROI** and drag the region. The spectra and selected metric update for the displayed cubes.

![Two measured hyperspectral cubes shown together with an image region, overlapping spectra, and a peak-wavelength comparison](docs/screenshots/cube-overlay.jpg)

## Hyperspectral comparison

1. Choose **Hyperspectral comparison** and select two or more PHySpec-layout `.h5` cubes. The first cube is the reference.
2. Move the wavelength slider to browse the images together. Click an image to compare the same region across cubes. Right-click an image to return to the whole field.
3. Read the spectra on the lower left and the ratios to the reference on the lower right. Select **band**, **peak**, or **none** to change the normalisation.

![Two measured cube slices side by side with their spectra and the ratio to the reference cube](docs/screenshots/hyperspectral-comparison.jpg)

The screenshots use measured data with simplified filenames.
