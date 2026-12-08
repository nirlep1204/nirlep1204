<div align="center">

# Nirlep Makwana

**Machine Learning Systems · Computer Vision · Open-Source Engineering**

[![GitHub](https://img.shields.io/badge/GitHub-@nirlep1204-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/nirlep1204)
![Location](https://img.shields.io/badge/India-0F172A?style=for-the-badge)
![Merged Upstream PRs](https://img.shields.io/badge/Merged%20Upstream%20PRs-4-2EA44F?style=for-the-badge&logo=git&logoColor=white)
![Profile Views](https://komarev.com/ghpvc/?username=nirlep1204&label=Profile%20Views&color=0e75b6&style=for-the-badge)

</div>

<br/>

Computer Science engineer focused on **computer vision pipelines**, **first-principles ML algorithms**, and **upstream open-source engineering** across Python, PyTorch, and Go — shipping verified bug fixes, numerical precision improvements, 3D vision workflows, and production tooling.

---

### Core Focus

- **Computer Vision & Spatial Geometry** — Instance segmentation, depth back-projection, non-maximum suppression, tiled training/inference pipelines, and geometric tensor augmentations.
- **ML & Routing Systems** — Implementing neural networks and classical ML from first principles (`mymllib`), alongside multi-objective VRP & traffic simulation systems (`AeroRoute-Studio`).
- **Upstream Open Source** — Delivering tested, CI-verified contributions with clean typing, regression tests, and reproducible engineering standards.

---

### Open Source Contributions

#### Merged Upstream PRs

| Repository | PR | Area | Summary | Status |
| :--- | :--- | :--- | :--- | :--- |
| **ultralytics/ultralytics** | [**#27623**](https://github.com/ultralytics/ultralytics/pull/27623) | 3D Vision / Docs | Added camera-frame 3D `(X, Y, Z)` back-projection and visible extent estimation combining depth maps, instance segmentation masks, calibrated intrinsics, and 5th–95th percentile depth filtering | `Merged` |
| **roboflow/supervision** | [**#3098**](https://github.com/roboflow/supervision/pull/3098) | Detection / NMS | Fixed Gaussian Soft-NMS candidate ordering to dynamically re-select the highest current decayed score at each suppression step | `Merged · v0.33.0` |
| **BaaRai/ARTEX** | [**#820**](https://github.com/BaaRai/ARTEX/pull/820) | Containers / CLI | Updated the Docker upgrade workflow to recreate `artex-runner` alongside `artex` during container updates | `Merged` |
| **BaaRai/ARTEX** | [**#536**](https://github.com/BaaRai/ARTEX/pull/536) | Go / Observability | Migrated server management and control logging from `log.Printf` to structured `log/slog` logging | `Merged` |

<details>
<summary><strong>Active Upstream PRs Under Review</strong> (3 open)</summary>

| Repository | PR | Summary | Status |
| :--- | :--- | :--- | :--- |
| **kornia/kornia** | [**#7028**](https://github.com/kornia/kornia/pull/7028) | `feat(augmentation): add RandomGridDistortion (#6782)` — PyTorch geometric grid-distortion augmentation with coordinate inverse transform and mask support | `Open` |
| **roboflow/supervision** | [**#3174**](https://github.com/roboflow/supervision/pull/3174) | `feat(detection): add TrainingSlicer for tiled training data generation` — Configurable tile slicing, edge-tile alignment, and clipped label remapping | `Open` |
| **EleutherAI/lm-evaluation-harness** | [**#4695**](https://github.com/EleutherAI/lm-evaluation-harness/pull/4695) | `fix(hf): detect generate_until auto batch size using request lengths` — Accurate OOM batch-size probing for Hugging Face generation evaluation | `Open` |

</details>

---

### Selected Engineering Projects

| Project | Overview | Architecture & Stack |
| :--- | :--- | :--- |
| [**AeroRoute-Studio**](https://github.com/nirlep1204/AeroRoute-Studio) | Interactive multi-objective pathfinding, SOTA Vehicle Routing (**PyVRP** & **OR-Tools**) benchmarking, dynamic traffic/obstacle simulation, and City Map Builder | `Python` · `FastAPI` · `JavaScript` · `MapLibre GL` · `Docker` · `Ruff` · `Mypy` |
| [**mymllib**](https://github.com/nirlep1204/mymllib) | Machine learning library implemented from scratch without high-level ML frameworks — custom neural networks, classical algorithms, preprocessing, cross-validation, and ensemble methods | `Python` · `NumPy` · `pytest` · `GitHub Actions` |

---

### Tech Stack

| Domain | Technologies |
| :--- | :--- |
| **Languages** | ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black) |
| **ML & Computer Vision** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white) ![Ultralytics](https://img.shields.io/badge/Ultralytics-111F68?style=for-the-badge&logo=yolo&logoColor=white) ![OR-Tools & PyVRP](https://img.shields.io/badge/OR--Tools%20%2F%20PyVRP-1E293B?style=for-the-badge) |
| **Backend, Maps & Infra** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![MapLibre GL](https://img.shields.io/badge/MapLibre%20GL-396CB2?style=for-the-badge) ![Make](https://img.shields.io/badge/Make-427819?style=for-the-badge&logo=cmake&logoColor=white) |
| **Testing & Quality** | ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white) ![Ruff](https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black) ![Mypy](https://img.shields.io/badge/Mypy-2A6DB2?style=for-the-badge) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white) |

---

### GitHub Analytics & Contributor Impact

<p align="center">
  <img src="https://github-readme-stats.shion.dev/api?username=nirlep1204&theme=tokyonight&hide_border=true&include_all_commits=true&count_private=true&show_icons=true&hide_rank=true" alt="GitHub Stats" height="175" />
  <img src="https://streak-stats.demolab.com/?user=nirlep1204&theme=tokyonight&hide_border=true" alt="GitHub Streak" height="175" />
</p>

<p align="center">
  <img src="https://github-contributor-stats.vercel.app/api?username=nirlep1204&limit=5&theme=tokyonight&combine_all_yearly_contributions=true&hide_border=true" alt="Top Contributed Repositories" height="190" />
  <img src="https://github-readme-stats.shion.dev/api/top-langs/?username=nirlep1204&theme=tokyonight&hide_border=true&include_all_commits=true&count_private=true&layout=compact" alt="Most Used Languages" height="190" />
</p>

<p align="center">
  <img src="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=tokyonight" alt="Developer Quote" />
</p>

<!-- Built with live widgets from GPRM (https://gprm.itsvg.in) -->
