
###  Features Successfully Implemented

1. **Model Preparation**

   * Integrated the ASR model from NVIDIA NeMo: [`stt_hi_conformer_ctc_medium`](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_hi_conformer_ctc_medium/files).
   * Verified functionality to handle 5–10 second single-channel `.wav` files sampled at 16kHz.

2. **FastAPI Application**

   * Developed a FastAPI backend with a `/transcribe` POST endpoint.
   * Endpoint accepts `.wav` audio files and returns transcribed text as JSON.
   * Implemented input validation for file type and duration.
   * Asynchronous request handling is used where applicable (noting that NVIDIA NeMo models are not natively async-compatible; see below).

3. **Containerization**

   * Dockerized the FastAPI application.
   * Used a Python slim base image for reduced size and faster build.
   * Exposes the FastAPI server on port `8000`.

4. **Documentation**

   * Created a `README.md` with:

     * Build and run instructions.
     * Sample `curl` command to test the API.
     * Notes on design considerations.



### Issues Faced During Development

* **ONNX Model Export**
  The biggest challenge was converting the NVIDIA NeMo ASR model to the ONNX format. The model includes dynamic components (like audio preprocessing and tokenizer layers) which are not fully compatible with standard ONNX export pipelines. This led to runtime failures or incomplete model exports.



###  Component Not Implemented

* **ONNX Optimization**
  The model was **not optimized using ONNX** due to compatibility limitations during export.
  Despite attempts using PyTorch's `torch.onnx.export`, the dynamic nature of the NeMo model (especially tokenizer and feature extractor) caused issues.

---

###  Plan to Overcome Challenges

* Explore ONNX support through NVIDIA NeMo's newer [NeMo Export Tooling](https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/stable/tools/export.html).
* Alternatively, switch to a pre-exported ONNX-compatible ASR model (e.g., from HuggingFace or an open-source variant like Whisper) and integrate it with the same FastAPI backend.
* If model optimization is critical, consider deploying via NVIDIA Triton Inference Server which supports NeMo and ONNX runtime execution.



