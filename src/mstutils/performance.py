class Performance:
    @staticmethod
    def clear_gpu_memory() -> None:
        """Clears PyTorch CUDA cache and runs garbage collection."""
        import gc
        import torch

        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()