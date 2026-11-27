# mstutils

A lightweight personal utility package designed primarily for Google Colab workflows. It provides quick helpers for PyTorch GPU memory cleanup and CUDA inspection, batch PIL image handling, Matplotlib grid plotting, and terminal/plot styling.

> [!IMPORTANT]
> **Note:** This package is tailored for personal research and Colab notebooks. Breaking changes may occur without notice.

## Installation

```bash
pip install mstutils
```

To upgrade to the latest release in Google Colab:

```bash
pip install -q --upgrade mstutils
```

## Usage

### GPU Memory Cleanup & CUDA Info

Clears Python garbage collection and empties the PyTorch CUDA cache if a GPU is available, or inspects the active CUDA device and PyTorch versions:

```python
from mstutils import Performance

Performance.clear_gpu_memory()

info = Performance.get_cuda_info()
print(info.DEVICE, info.CUDA_VERSION, info.TORCH_VERSION)
```

### Image Helpers

Load, manage, and export PIL images easily:

```python
from mstutils import ImageHelpers

helper = ImageHelpers()

# Load from a URL
helper.load_image_from_url("https://example.com/sample.jpg")

# Load a single image or a list of paths
helper.load_image_from_disk("./input.png")
stats = helper.load_images_from_path(["./a.jpg", "./b.png"])

# Load all matching images from a directory
helper.load_images_from_disk(path="./images/", extensions=["jpg", "png"])

# Save all stored images sequentially (0.png, 1.png, ...)
helper.save_images(path="./output/")
```

### Image Grid Plotting

Plot a list of PIL images in a Matplotlib grid:

```python
from mstutils import ImagePlotter

plotter = ImagePlotter(cols=3)
plotter.plot_images(helper.images)
```

### Console & Plot Styling

Use ANSI color codes for terminal output and configure Matplotlib with a dark background theme:

```python
from mstutils import cc, setup_plt

print(f"{cc.OKGREEN}Training complete!{cc.E}")

setup_plt()
```

## Requirements

* Python `>=3.10`
* `pillow >= 10.0.0`
* `requests >= 2.31.0`
* `torch` *(optional, required for `Performance`)*
* `matplotlib` *(optional, required for `ImagePlotter` and `setup_plt`)*
