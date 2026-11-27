from __future__ import annotations
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from PIL import Image


class ImageHelpers:
    def __init__(self) -> None:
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


class ImagePlotter():
    def __init__(self, cols: int = 3):
        self.cols = cols
        self.rows = 1

    def plot_images(self, images: list[Image.Image]):
        if len(images) == 0:
            return
        self.cols = min(self.cols, len(images))
        if len(images) % self.cols == 0:
            self.rows = len(images) // self.cols
        else:
            self.rows = len(images) // self.cols + 1
        fig, ax = plt.subplots(self.rows, self.cols, figsize=(15, 15))
        for i, ax in enumerate(ax.flatten()):
            ax.axis('off')
            try:
                ax.imshow(images[i])
            except IndexError as _e:
                break