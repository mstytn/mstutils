# mstutils

A lightweight personal utility package designed primarily for Google Colab workflows. It provides quick helpers for PyTorch GPU memory cleanup and batch image handling (loading from local paths, directories, or URLs, and saving results).

>[!IMPORTANT]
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

### GPU Memory Cleanup

Clears Python garbage collection and empties the PyTorch CUDA cache if a GPU is available:

```python
from mstutils import Performance

Performance.clear_gpu_memory()

```

### Image Helpers

Load, manage, and export PIL images easily:

```python
from mstutils import ImageHelpers

helper = ImageHelpers()

# Load from a URL
helper.load_image_from_url("[https://example.com/sample.jpg](https://example.com/sample.jpg)")

# Load a single image or a list of paths
helper.load_image_from_disk("./input.png")
stats = helper.load_images_from_path(["./a.jpg", "./b.png"])

# Load all matching images from a directory
helper.load_images_from_disk(path="./images/", extensions=["jpg", "png"])

# Save all stored images sequentially (0.png, 1.png, ...)
helper.save_images(path="./output/")

```

## Requirements

* Python `>=3.10`
* `pillow >= 10.0.0`
* `requests >= 2.31.0`
* `torch` *(optional, required only for `Performance.clear_gpu_memory()`)*
