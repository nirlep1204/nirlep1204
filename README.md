<div align="center">

# Nirlep Makwana

**Machine Learning Systems · Computer Vision · Open-Source Engineering**

[![GitHub](https://img.shields.io/badge/GitHub-@nirlep1204-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/nirlep1204)
![Location](https://img.shields.io/badge/India-0F172A?style=flat-square&logoColor=white)
![Merged Upstream PRs](https://img.shields.io/badge/Merged%20Upstream%20PRs-6-2EA44F?style=flat-square&logo=git&logoColor=white)

</div>

Computer Science engineer focused on **computer vision pipelines**, **LLM inference & evaluation tooling**, **first-principles ML algorithms**, and **upstream open-source engineering** across Python, PyTorch, and Go — shipping verified bug fixes, numerical precision improvements, 3D vision workflows, and production tooling.

---

### Core Focus

- **Computer Vision & Spatial Geometry** — Instance segmentation, depth back-projection, non-maximum suppression, tiled inference/training pipelines, and geometric tensor augmentations.
- **LLM Serving & ML Systems** — Streaming tool-call parsing and auto batch-size probing (`vLLM`, `lm-evaluation-harness`), classical ML & neural networks from scratch (`mymllib`), and multi-objective VRP & traffic simulation (`AeroRoute-Studio`).
- **Upstream Open Source** — Delivering tested, CI-verified contributions with clean typing, regression tests, and reproducible engineering standards.

---

### Open Source Contributions

#### Merged Upstream PRs

| Repository | PR | Area | Summary | Status |
| :--- | :--- | :--- | :--- | :--- |
| **kornia/kornia** | [**#7028**](https://github.com/kornia/kornia/pull/7028) | Augmentation / Geometry | Added `RandomGridDistortion` (`#6782`) PyTorch geometric grid-distortion augmentation with coordinate inverse transform, mask support, and `torch.compile` compatibility | `Merged` |
| **roboflow/supervision** | [**#3210**](https://github.com/roboflow/supervision/pull/3210) | Detection / Tracking | Added `DetectionsSmoother` window-length validation and aligned heterogeneous `class_id` and `data` keys when merging detections | `Merged · v0.33.2` |
| **ultralytics/ultralytics** | [**#27623**](https://github.com/ultralytics/ultralytics/pull/27623) | 3D Vision / Docs | Added camera-frame 3D `(X, Y, Z)` back-projection and visible extent estimation combining depth maps, instance segmentation masks, calibrated intrinsics, and 5th–95th percentile depth filtering | `Merged` |
| **roboflow/supervision** | [**#3098**](https://github.com/roboflow/supervision/pull/3098) | Detection / NMS | Fixed Gaussian Soft-NMS candidate ordering to dynamically re-select the highest current decayed score at each suppression step | `Merged · v0.33.0` |
| **BaaRai/ARTEX** | [**#820**](https://github.com/BaaRai/ARTEX/pull/820) | Containers / CLI | Updated the Docker upgrade workflow to recreate `artex-runner` alongside `artex` during container updates | `Merged` |
| **BaaRai/ARTEX** | [**#536**](https://github.com/BaaRai/ARTEX/pull/536) | Go / Observability | Migrated server management and control logging from `log.Printf` to structured `log/slog` logging | `Merged` |

<details>
<summary><strong>Active Upstream PRs Under Review</strong> (2 open)</summary>

| Repository | PR | Summary | Status |
| :--- | :--- | :--- | :--- |
| **vllm-project/vllm** | [**#75347**](https://github.com/vllm-project/vllm/pull/75347) | `[Tool Parser] Fix split delimiter buffering in GigaChat3 streaming parser` — Safely buffer partial tool-call delimiters across streamed token chunks | `Open` |
| **EleutherAI/lm-evaluation-harness** | [**#4695**](https://github.com/EleutherAI/lm-evaluation-harness/pull/4695) | `fix(hf): detect generate_until auto batch size using request lengths` — Accurate OOM batch-size probing for Hugging Face generation evaluation | `Open` |

</details>

---

### Selected Engineering Projects

| Project | Overview | Architecture & Stack |
| :--- | :--- | :--- |
| [**AeroRoute-Studio**](https://github.com/nirlep1204/AeroRoute-Studio) | Interactive multi-objective pathfinding, SOTA Vehicle Routing (**ALNS**, **PyVRP** & **OR-Tools**) with capability compatibility gating & independent validation, mileage-based fleet costing, dynamic traffic simulation, and Custom Map Builder | `Python` · `FastAPI` · `JavaScript` · `MapLibre GL` · `Docker` · `Ruff` · `Mypy` |
| [**cielab-attention-colorization**](https://github.com/nirlep1204/cielab-attention-colorization) | Controlled CIE L\*a\*b\* deep image colorization research pipeline on COCO 2017 — Attention U-Net with differential ResNet50 fine-tuning, Spectral-Normalized Hinge PatchGAN diagnostics, PixelShuffle/NoGAN/DDColor ablations, and Clean-FID, LPIPS & ΔE2000 benchmarking | `Python` · `PyTorch` · `CUDA AMP` · `Clean-FID` · `LPIPS` · `unittest` · `GitHub Actions` |
| [**mymllib**](https://github.com/nirlep1204/mymllib) | Machine learning library implemented from scratch without high-level ML frameworks — custom neural networks, classical algorithms, preprocessing, cross-validation, and ensemble methods | `Python` · `NumPy` · `pytest` · `GitHub Actions` |

---

### Technical Stack

| Domain | Technologies |
| :--- | :--- |
| **Languages** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) |
| **ML & Computer Vision** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) ![Ultralytics](https://img.shields.io/badge/Ultralytics-111F68?style=flat-square&logo=yolo&logoColor=white) ![OR-Tools](https://img.shields.io/badge/OR--Tools%20%2F%20PyVRP-1E293B?style=flat-square) |
| **Backend, Maps & Infra** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![MapLibre GL](https://img.shields.io/badge/MapLibre%20GL-396CB2?style=flat-square) ![Makefile](https://img.shields.io/badge/Make-427819?style=flat-square&logo=cmake&logoColor=white) |
| **Testing & Quality** | ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![Ruff](https://img.shields.io/badge/Ruff-D7FF64?style=flat-square&logo=ruff&logoColor=black) ![Mypy](https://img.shields.io/badge/Mypy-2A6DB2?style=flat-square) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) |
