from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from PIL import Image


class ImageHelpers:
    """Helper class for loading, managing, and saving PIL images."""

    def __init__(self) -> None:
        """Initializes ImageHelpers with an empty image list."""
        # Lazy imports kept inside methods so module import never fails without dependencies
        from PIL import Image
        self._Image = Image
        self.images: list[Image.Image] = []

    def add_image(self, image: Image.Image) -> None:
        """Appends an existing PIL Image object to the internal list."""
        self.images.append(image)

    def load_images_from_path(self, paths: list[str]) -> dict[str, bool | int]:
        """Loads multiple images from a list of file paths and returns load statistics."""
        stat: dict[str, bool | int] = {
            "all": False,
            "total": len(paths),
            "loaded": 0,
            "failed": 0,
        }
        for p in paths:
            try:
                # Copy image in memory so file handles do not stay locked
                with self._Image.open(p) as img:
                    self.images.append(img.copy())
                stat["loaded"] += 1
            except Exception as e:
                print(f"Failed to load {p}: {e}")
                stat["failed"] += 1

        stat["all"] = stat["loaded"] == stat["total"]
        return stat

    def load_image_from_url(self, url: str) -> Image.Image:
        """Downloads an image from a URL, stores it, and returns the PIL Image."""
        import requests

        response = requests.get(url, stream=True, timeout=15)
        response.raise_for_status()
        img = self._Image.open(response.raw)
        img.load()  # Force download completion before stream closes
        self.images.append(img)
        return img

    def save_images(self, path: str = "./") -> None:
        """Saves all stored images sequentially as PNG files."""
        target_dir = Path(path)
        target_dir.mkdir(parents=True, exist_ok=True)
        for i, image in enumerate(self.images):
            image.save(target_dir / f"{i}.png")

    def load_images_from_disk(
        self, path: str = "./", extensions: list[str] | None = None
    ) -> None:
        """Loads all matching images from a directory."""
        if extensions is None:
            extensions = ["jpg", "png", "jpeg"]

        target_dir = Path(path)
        for ext in extensions:
            for file_path in target_dir.glob(f"*.{ext}"):
                with self._Image.open(file_path) as img:
                    self.images.append(img.copy())

    def load_image_from_disk(self, path: str) -> None:
        """Loads a single image from disk."""
        with self._Image.open(path) as img:
            self.images.append(img.copy())


class ImagePlotter:
    """Utility for plotting a list of PIL images in a Matplotlib grid."""

    def __init__(self, cols: int = 3) -> None:
        """Initializes ImagePlotter with the target number of grid columns."""
        self.cols = cols
        self.rows = 1

    def plot_images(self, images: list[Image.Image]) -> None:
        """Plots the given list of PIL images in a grid layout."""
        if len(images) == 0:
            return

        import matplotlib.pyplot as plt

        self.cols = min(self.cols, len(images))
        if len(images) % self.cols == 0:
            self.rows = len(images) // self.cols
        else:
            self.rows = len(images) // self.cols + 1
        fig, ax = plt.subplots(self.rows, self.cols, figsize=(15, 15))
        axes = [ax] if self.rows * self.cols == 1 else ax.flatten()
        for i, axis in enumerate(axes):
            axis.axis('off')
            try:
                axis.imshow(images[i])
            except IndexError:
                break