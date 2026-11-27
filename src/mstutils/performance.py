from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CudaInfo:
    """Container for CUDA device and PyTorch version information."""

    DEVICE: str
    CUDA_VERSION: str
    TORCH_VERSION: str


class Performance:
    """Utilities for PyTorch GPU memory management and CUDA inspection."""

    @staticmethod
    def clear_gpu_memory() -> None:
        """Clears PyTorch CUDA cache and runs garbage collection."""
        import gc
        import torch

        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    @staticmethod
    def get_cuda_info() -> CudaInfo:
        """Gets CUDA device information and PyTorch versions."""
        import torch

        device = (
            torch.cuda.get_device_name(0)
            if torch.cuda.is_available()
            else "cpu"
        )
        cuda_version = torch.version.cuda or "N/A"
        return CudaInfo(
            DEVICE=device,
            CUDA_VERSION=cuda_version,
            TORCH_VERSION=torch.__version__,
        )



