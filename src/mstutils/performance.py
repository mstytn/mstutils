from dataclasses import dataclass


@dataclass
class CudaInfo:
    DEVICE: str
    CUDA_VERSION: str
    TORC_VERSION: str

class Performance:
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
        """Gets cuda information and torch versions"""
        return CudaInfo(
            DEVICE=torch.cuda.get, 
            CUDA_VERSION=torch.version.cuda,
            TORC_VERSION=torch.__version__
        )



