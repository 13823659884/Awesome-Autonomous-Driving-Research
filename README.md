# Awesome Physical AI for Autonomous Driving

自动驾驶与物理 AI 学术资源库

<!-- stats:start -->
[![GitHub stars](https://img.shields.io/github/stars/13823659884/Awesome-Physical-AI-for-Autonomous-Driving?style=flat-square&logo=github)](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/stargazers) [![Papers and resources: 501](https://img.shields.io/badge/Records-501-blue?style=flat-square)](data/papers.json) ![Last updated: 2026-12-09](https://img.shields.io/badge/Updated-2026--12--09-informational?style=flat-square) [![GitHub Actions status](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml/badge.svg)](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml)
<!-- stats:end -->

A curated paper and resource index for vehicle dynamics, physics-informed learning, driving world models, planning, control and closed-loop evaluation. The [structured catalog](data/papers.json) includes authors, Chinese summaries and verification sources.

<a name="evolution-of-autonomous-driving-and-physical-ai"></a>

## 🕰️ Evolution of Autonomous Driving and Physical AI

<p align="center">
  <a href="assets/figures/automated-driving-evolution-light.png">
    <img src="assets/figures/automated-driving-evolution-light.png" width="960" alt="Timeline of modular, end-to-end, vision–language–action and world-model research in autonomous driving and its convergence with Physical AI">
  </a>
</p>

<sub>Representative milestones across parallel research directions. Figure supplied by the authors of a review manuscript under revision. <a href="assets/figures/automated-driving-evolution-original.png">Original figure</a></sub>

<a name="latest-updates"></a>

## 🔥 Latest Updates

<!-- latest:start -->
**2026-12-09** · 75 entries added.

- [CaRS: A Causal Intervention Segmentation Framework and Benchmark Dataset for Autonomous Driving under Transitional Weather Conditions](https://openaccess.thecvf.com/content/WACV2026/html/Madhavi_CaRS_A_Causal_Intervention_Segmentation_Framework_and_Benchmark_Dataset_for_WACV_2026_paper.html) · [Datasets, Simulation and Benchmarks](#category-datasets-simulation)
- [Percept-WAM: Perception-Enhanced World-Awareness-Action Model for Robust End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Percept-WAM_Perception-Enhanced_World-Awareness-Action_Model_for_Robust_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) · [Autonomous Driving Paradigms](#category-driving-paradigms)
- [AXE: AlpaSim E2E Closed Loop Challenge Technical Report](https://arxiv.org/abs/2611.30511) · [Planning, Decision-Making and Control](#category-planning-control)
- [Contingency Planning for Safety-Critical Autonomous Vehicles: A Review and Perspectives](https://arxiv.org/abs/2601.14880) · [Surveys and Foundations](#category-surveys-foundations)
- [Human-Guided Continual Learning for Personalized Decision-Making of Autonomous Driving](https://doi.org/10.1109/tits.2024.3524609) · [Closed-Loop Learning and Adaptation](#category-adaptation)
<!-- latest:end -->

[Catalog history](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/commits/main/) · [Update runs](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml)

<a name="contents"></a>

## 📑 Table of Contents

[Timeline](#evolution-of-autonomous-driving-and-physical-ai) · [Latest updates](#latest-updates) · [Research resources](#open-source-projects-and-research-resources) · [Contributing](#contributing-and-updates) · [Star history](#star-history)

<!-- toc:start -->
- [📚 Surveys and Foundations](#category-surveys-foundations) (30)
  - [World Models, Physical AI and Embodied AI](#topic-surveys-foundations-world-models-and-physical-ai)
  - [Driving Surveys and Foundations](#topic-surveys-foundations-driving-surveys-and-foundations)
- [🚗 Autonomous Driving Paradigms](#category-driving-paradigms) (102)
  - [Vision–Language–Action Models](#topic-driving-paradigms-vision-language-action)
  - [Language, Knowledge and Reasoning](#topic-driving-paradigms-language-and-knowledge)
  - [Modular, End-to-End and Hybrid Systems](#topic-driving-paradigms-modular-and-end-to-end)
- [⚙️ Vehicle State Estimation and Dynamics](#category-vehicle-dynamics) (4)
  - [Tire–Road Interaction and Friction](#topic-vehicle-dynamics-tire-road-interaction)
  - [Vehicle State Estimation and Dynamics Models](#topic-vehicle-dynamics-states-and-dynamics)
- [🧠 Physics-Informed and Hybrid Learning](#category-physics-informed) (8)
  - [Physics-Informed Networks and Neural Dynamics](#topic-physics-informed-physics-informed-models)
  - [Physics–Data Hybrid and Residual Learning](#topic-physics-informed-hybrid-and-residual)
- [🌍 World Models for Autonomous Driving](#category-world-model) (269)
  - [Physics-Aware World Models](#topic-world-model-physics-aware)
  - [Model-Based Reinforcement Learning](#topic-world-model-model-based-rl)
  - [World Models for Planning](#topic-world-model-planning-with-world-models)
  - [Action-Conditioned World Models](#topic-world-model-action-conditioned)
  - [BEV and Occupancy World Models](#topic-world-model-bev-and-occupancy)
  - [3D and 4D World Models](#topic-world-model-three-and-four-dimensional)
  - [Video Generation World Models](#topic-world-model-video-generation)
  - [Latent World Models](#topic-world-model-latent-world-models)
  - [Other Scene Prediction and Generation Methods](#topic-world-model-scene-prediction-and-generation)
- [🎯 Planning, Decision-Making and Control](#category-planning-control) (28)
  - [Safety, Reachability and Risk](#topic-planning-control-safety-and-reachability)
  - [Model Predictive Control and Motion Control](#topic-planning-control-mpc-and-motion-control)
  - [Planning, Trajectories and Driving Policies](#topic-planning-control-driving-planners-and-policies)
- [🔄 Closed-Loop Learning and Adaptation](#category-adaptation) (6)
  - [Sim-to-Real, Transfer and Data-Centric Learning](#topic-adaptation-transfer-and-data)
  - [Online and Continual Learning](#topic-adaptation-online-and-continual)
- [📊 Datasets, Simulation and Benchmarks](#category-datasets-simulation) (54)
  - [Simulators and Scenario Generation](#topic-datasets-simulation-simulators-and-scenarios)
  - [Closed-Loop Evaluation and Safety](#topic-datasets-simulation-closed-loop-and-safety)
  - [Datasets and Perception Benchmarks](#topic-datasets-simulation-datasets-and-perception)
<!-- toc:end -->

<!-- catalog:start -->

<!-- category-surveys-foundations:start -->

<!-- intro-surveys-foundations:start -->

<a name="category-surveys-foundations"></a>

## 📚 Surveys and Foundations · 30

Driving systems, embodied and physical AI, world-model surveys and foundational methods.

<!-- intro-surveys-foundations:end -->

<!-- topic-surveys-foundations-world-models-and-physical-ai:start -->

<a name="topic-surveys-foundations-world-models-and-physical-ai"></a>

### World Models, Physical AI and Embodied AI

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [A Tutorial on World Models and Physical AI](https://arxiv.org/abs/2606.12783) <!-- paper:arxiv-2606-12783 --> | arXiv 2026 | — |
| [**BirdDreams**: Joint Perspective and BEV Video Generation for a Plausible, Reactive Driving World Model](https://arxiv.org/abs/2611.14815) <!-- paper:arxiv-2611-14815 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.nvidia.com/labs/sil/projects/birddreams/) |
| [World Models for Embodied Intelligence: From Plausible to Controllable to Actionable](https://arxiv.org/abs/2609.16697) <!-- paper:arxiv-2609-16697 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://3dagentworld.github.io/EmbodiedWM/) |
| [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) <!-- paper:arxiv-2510-16732 --> | arXiv 2025 | — |
| [A Survey of World Models for Autonomous Driving](https://arxiv.org/abs/2501.11260) <!-- paper:arxiv-2501-11260 --> | arXiv 2025 | — |
| [Aligning Cyber Space With Physical World: A Comprehensive Survey on Embodied AI](https://doi.org/10.1109/tmech.2025.3574943) <!-- paper:doi-10-1109-tmech-2025-3574943 --> | IEEE/ASME T-Mech 2025 | — |
| [From 2D to 3D Cognition: A Brief Survey of General World Models](https://arxiv.org/abs/2506.20134) <!-- paper:arxiv-2506-20134 --> | arXiv 2025 | — |
| [The Role of World Models in Shaping Autonomous Driving: A Comprehensive Survey](https://arxiv.org/abs/2502.10498) <!-- paper:driving-world-model-survey --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://github.com/LMD0311/Awesome-World-Model) |
| [The Safety Challenge of World Models for Embodied AI Agents: A Review](https://arxiv.org/abs/2510.05865) <!-- paper:arxiv-2510-05865 --> | arXiv 2025 | — |
| [Exploring the Interplay Between Video Generation and World Models in Autonomous Driving: A Survey](https://arxiv.org/abs/2411.02914) <!-- paper:arxiv-2411-02914 --> | arXiv 2024 | — |
| [Is Sora a World Simulator? A Comprehensive Survey on General World Models and Beyond](https://arxiv.org/abs/2405.03520) <!-- paper:arxiv-2405-03520 --> | arXiv 2024 | — |
| [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://arxiv.org/abs/2411.14499) <!-- paper:arxiv-2411-14499 --> | arXiv 2024 | — |
| [World Models for Autonomous Driving: An Initial Survey](https://arxiv.org/abs/2403.02622) <!-- paper:arxiv-2403-02622 --> | arXiv 2024 | — |
| [Physics-informed machine learning](https://doi.org/10.1038/s42254-021-00314-5) <!-- paper:doi-10-1038-s42254-021-00314-5 --> | Nature Reviews Physics 2021 | — |
<!-- topic-surveys-foundations-world-models-and-physical-ai:end -->

<!-- topic-surveys-foundations-driving-surveys-and-foundations:start -->

<a name="topic-surveys-foundations-driving-surveys-and-foundations"></a>

### Driving Surveys and Foundations

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Comprehensive Overview and Comparative Assessment of Model-Based Methods for Vehicle State Estimation](https://doi.org/10.31181/rme497) <!-- paper:doi-10-31181-rme497 --> | Reports in Mechanical Engineering 2026 | — |
| [Contingency Planning for Safety-Critical Autonomous Vehicles: A Review and Perspectives](https://arxiv.org/abs/2601.14880) <!-- paper:arxiv-2601-14880 --> | arXiv 2026 | — |
| [**KalmanFormer**: using transformer to model the Kalman Gain in Kalman Filters](https://doi.org/10.3389/fnbot.2024.1460255) <!-- paper:doi-10-3389-fnbot-2024-1460255 --> | Frontiers in Neurorobotics 2025 | — |
| [Testing and Verification of Connected and Autonomous Vehicles: A Review](https://doi.org/10.3390/electronics14030600) <!-- paper:doi-10-3390-electronics14030600 --> | Electronics 2025 | — |
| [A review on estimation of vehicle tyre-road friction](https://doi.org/10.1504/ijhvs.2024.136242) <!-- paper:doi-10-1504-ijhvs-2024-136242 --> | International Journal of Heavy Vehicle Systems 2024 | — |
| [A Survey for Foundation Models in Autonomous Driving](https://arxiv.org/abs/2402.01105) <!-- paper:arxiv-2402-01105 --> | arXiv 2024 | — |
| [Choose Your Simulator Wisely: A Review on Open-source Simulators for Autonomous Driving](https://doi.org/10.1109/TIV.2024.3374044) <!-- paper:arxiv-2311-11056 --> | IEEE T-IV 2024 | — |
| [End-to-End Autonomous Driving: Challenges and Frontiers](https://doi.org/10.1109/tpami.2024.3435937) <!-- paper:doi-10-1109-tpami-2024-3435937 --> | IEEE TPAMI 2024 | — |
| [A Survey on Multimodal Large Language Models for Autonomous Driving](https://arxiv.org/abs/2311.12320) <!-- paper:arxiv-2311-12320 --> | arXiv 2023 | — |
| [**LLM4Drive**: A Survey of Large Language Models for Autonomous Driving](https://arxiv.org/abs/2311.01043) <!-- paper:llm4drive --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://github.com/Thinklab-SJTU/Awesome-LLM4AD) |
| [Vision Language Models in Autonomous Driving: A Survey and Outlook](https://arxiv.org/abs/2310.14414) <!-- paper:arxiv-2310-14414 --> | arXiv 2023 | — |
| [Getting to Know Autonomous Vehicles](https://developer.nvidia.com/blog/getting-to-know-autonomous-vehicles/) <!-- paper:nvidia-getting-to-know-autonomous-vehicles --> | NVIDIA Technical Blog 2022 | — |
| [A Survey of Autonomous Driving: Common Practices and Emerging Technologies](https://ieeexplore.ieee.org/document/9046805) <!-- paper:doi-10-1109-access-2020-2983149 --> | IEEE Access 2020 | — |
| [A Review of Motion Planning Techniques for Automated Vehicles](https://doi.org/10.1109/tits.2015.2498841) <!-- paper:doi-10-1109-tits-2015-2498841 --> | IEEE T-ITS 2016 | — |
| [A Survey of Motion Planning and Control Techniques for Self-Driving Urban Vehicles](https://doi.org/10.1109/tiv.2016.2578706) <!-- paper:doi-10-1109-tiv-2016-2578706 --> | IEEE T-IV 2016 | — |
| [Vehicle Dynamics and Control](https://link.springer.com/book/10.1007/978-1-4614-1433-9) <!-- paper:doi-10-1007-978-1-4614-1433-9 --> | Springer 2012 | — |
<!-- topic-surveys-foundations-driving-surveys-and-foundations:end -->

<!-- category-surveys-foundations:end -->

<!-- category-driving-paradigms:start -->

<!-- intro-driving-paradigms:start -->

<a name="category-driving-paradigms"></a>
<a name="category-knowledge-driven"></a>

## 🚗 Autonomous Driving Paradigms · 102

Modular and end-to-end systems, knowledge-driven driving, vision–language–action and hybrid architectures.

<!-- intro-driving-paradigms:end -->

<!-- topic-driving-paradigms-vision-language-action:start -->

<a name="topic-driving-paradigms-vision-language-action"></a>

### Vision–Language–Action Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**AutoMoT**: A Unified Vision-Language-Action Model with Asynchronous Mixture -of-Transformers for End-to-End Autonomous Driving](https://proceedings.mlr.press/v306/huang26cb.html) <!-- paper:paper-3571116a062c --> | ICML 2026 | [![GitHub stars](https://img.shields.io/github/stars/OscarHuangWind/AutoMoT?style=flat-square&logo=github&label=Stars)](https://github.com/OscarHuangWind/AutoMoT) |
| [Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Drive_My_Way_Preference_Alignment_of_Vision-Language-Action_Model_for_Personalized_CVPR_2026_paper.html) <!-- paper:arxiv-2603-25740 --> | CVPR 2026 | — |
| [**DriveVLA-M0**: Failure-Aware Memory Augmentation for Autonomous Driving](https://arxiv.org/abs/2608.10413) <!-- paper:arxiv-2608-10413 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/ZebinX/DriveVLA-M0?style=flat-square&logo=github&label=Stars)](https://github.com/ZebinX/DriveVLA-M0) |
| [**DynVLA**: Learning World Dynamics for Action Reasoning in Autonomous Driving](https://proceedings.mlr.press/v306/shang26f.html) <!-- paper:arxiv-2603-11041 --> | ICML 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yaoyao-jpg.github.io/dynvla) |
| [Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving](https://arxiv.org/abs/2612.12009) <!-- paper:arxiv-2612-12009 --> | arXiv 2026 | — |
| [Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving](https://arxiv.org/abs/2612.02720) <!-- paper:arxiv-2612-02720 --> | arXiv 2026 | — |
| [**OpenDriveVLA**: Towards End-to-end Autonomous Driving with Large Vision Language Action Model](https://arxiv.org/abs/2503.23463) <!-- paper:opendrivevla --> | AAAI 2026 | [![GitHub stars](https://img.shields.io/github/stars/DriveVLA/OpenDriveVLA?style=flat-square&logo=github&label=Stars)](https://github.com/DriveVLA/OpenDriveVLA) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivevla.github.io/) |
| [**Percept-WAM**: Perception-Enhanced World-Awareness-Action Model for Robust End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Percept-WAM_Perception-Enhanced_World-Awareness-Action_Model_for_Robust_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:arxiv-2511-19221 --> | CVPR 2026 | — |
| [**SAMoE-VLA**: A Scene Adaptive Mixture-of-Experts Vision-Language-Action Model for Autonomous Driving](https://arxiv.org/abs/2603.08113) <!-- paper:arxiv-2603-08113 --> | arXiv 2026 | — |
| [Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving](https://arxiv.org/abs/2610.25734) <!-- paper:arxiv-2610-25734 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wj-cv.github.io/LECDrive/) |
| [Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs](https://arxiv.org/abs/2612.01806) <!-- paper:arxiv-2612-01806 --> | arXiv 2026 | — |
| [**VGGT-VLA-World**: Intent-Conditioned 3D World Evolution for Autonomous Driving](https://arxiv.org/abs/2610.11161) <!-- paper:arxiv-2610-11161 --> | arXiv 2026 | — |
| [**WCog-VLA**: A Dual-Level World-Cognitive Vision-Language-Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2607.08375) <!-- paper:arxiv-2607-08375 --> | arXiv 2026 | — |
| [**Alpamayo-R1**: Bridging Reasoning and Action Prediction for Generalizable Autonomous Driving in the Long Tail](https://arxiv.org/abs/2511.00088) <!-- paper:alpamayo-r1 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/NVlabs/alpamayo?style=flat-square&logo=github&label=Stars)](https://github.com/NVlabs/alpamayo) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://www.nvidia.com/en-us/solutions/autonomous-vehicles/alpamayo/llm-info/) |
| [**AutoVLA**: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning](https://doi.org/10.52202/085713-0942) <!-- paper:arxiv-2506-13757 --> | NeurIPS 2025 | [![GitHub stars](https://img.shields.io/github/stars/ucla-mobility/AutoVLA?style=flat-square&logo=github&label=Stars)](https://github.com/ucla-mobility/AutoVLA) |
| [**VLA-MP**: A Vision-Language-Action Framework for Multimodal Perception and Physics-Constrained Action Generation in Autonomous Driving](https://doi.org/10.3390/s25196163) <!-- paper:doi-10-3390-s25196163 --> | Sensors 2025 | — |
<!-- topic-driving-paradigms-vision-language-action:end -->

<!-- topic-driving-paradigms-language-and-knowledge:start -->

<a name="topic-driving-paradigms-language-and-knowledge"></a>

### Language, Knowledge and Reasoning

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**CoDriveD2T**: A Decision-to-Trajectory Grounding Framework for LLM-Based Cooperative Autonomous Driving](https://arxiv.org/abs/2612.09397) <!-- paper:arxiv-2612-09397 --> | arXiv 2026 | — |
| [**KnowVal**: A Knowledge-Augmented and Value-Guided Autonomous Driving System](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_KnowVal_A_Knowledge-Augmented_and_Value-Guided_Autonomous_Driving_System_CVPR_2026_paper.html) <!-- paper:knowval --> | CVPR 2026 | — |
| [**LWDrive**: Layer-Wise World-Model-Guided Vision-Language Model Planning for Autonomous Driving](https://arxiv.org/abs/2606.29879) <!-- paper:arxiv-2606-29879 --> | arXiv 2026 | — |
| [**SpaceDrive**: Infusing Spatial Awareness into VLM-based Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Li_SpaceDrive_Infusing_Spatial_Awareness_into_VLM-based_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:arxiv-2512-10719 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/zhenghao2519/SpaceDrive?style=flat-square&logo=github&label=Stars)](https://github.com/zhenghao2519/SpaceDrive) |
| [Spatial Retrieval Augmented Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Jia_Spatial_Retrieval_Augmented_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:spatial-rag-driving --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/SpatialRetrievalAD/End2End-Planning?style=flat-square&logo=github&label=Stars)](https://github.com/SpatialRetrievalAD/End2End-Planning) |
| [**VGGDrive**: Empowering Vision-Language Models with Cross-View Geometric Grounding for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_VGGDrive_Empowering_Vision-Language_Models_with_Cross-View_Geometric_Grounding_for_Autonomous_CVPR_2026_paper.html) <!-- paper:arxiv-2602-20794 --> | CVPR 2026 | — |
| [VLMs Guided Interpretable Decision Making in Autonomous Driving](https://openaccess.thecvf.com/content/WACV2026/html/Hu_VLMs_Guided_Interpretable_Decision_Making_in_Autonomous_Driving_WACV_2026_paper.html) <!-- paper:arxiv-2511-13881 --> | WACV 2026 | — |
| [**DriveMLM**: Aligning Multi-Modal Large Language Models with Behavioral Planning States for Autonomous Driving](https://doi.org/10.1007/s44267-025-00095-w) <!-- paper:arxiv-2312-09245 --> | Visual Intelligence 2025 | — |
| [**DriveVLM**: The Convergence of Autonomous Driving and Large Vision-Language Models](https://proceedings.mlr.press/v270/tian25c.html) <!-- paper:drivevlm --> | CoRL 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://tsinghua-mars-lab.github.io/DriveVLM/) |
| [**Occ-LLM**: Enhancing Autonomous Driving with Occupancy-Based Large Language Models](https://arxiv.org/abs/2502.06419) <!-- paper:arxiv-2502-06419 --> | arXiv 2025 | — |
| [**OmniDrive-R1**: Reinforcement-driven Interleaved Multi-modal Chain-of-Thought for Trustworthy Vision-Language Autonomous Driving](https://arxiv.org/abs/2512.14044) <!-- paper:omnidrive-r1 --> | arXiv 2025 | — |
| [**ReAL-AD**: Towards Human-Like Reasoning in End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_ReAL-AD_Towards_Human-Like_Reasoning_in_End-to-End_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:paper-fe5b1820ca14 --> | ICCV 2025 | — |
| [**AD-H**: Language-guided Autonomous Driving with Hierarchical Agents](https://arxiv.org/abs/2406.03474) <!-- paper:arxiv-2406-03474 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/zhangzaibin/AD-H?style=flat-square&logo=github&label=Stars)](https://github.com/zhangzaibin/AD-H) |
| [**BEV-TSR**: Text-Scene Retrieval in BEV Space for Autonomous Driving](https://arxiv.org/abs/2401.01065) <!-- paper:arxiv-2401-01065 --> | arXiv 2024 | — |
| [Delving into Multi-modal Multi-task Foundation Models for Road Scene Understanding: From Learning Paradigm Perspectives](https://arxiv.org/abs/2402.02968) <!-- paper:arxiv-2402-02968 --> | arXiv 2024 | — |
| [**DiLu**: A Knowledge-Driven Approach to Autonomous Driving with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2024/hash/93c936b9e492def9c00782cab79dbc6d-Abstract-Conference.html) <!-- paper:dilu --> | ICLR 2024 | [![GitHub stars](https://img.shields.io/github/stars/PJLab-ADG/DiLu?style=flat-square&logo=github&label=Stars)](https://github.com/PJLab-ADG/DiLu) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/DiLu/) |
| [**DriveGenVLM**: Real-world Video Generation for Vision Language Model based Autonomous Driving](https://arxiv.org/abs/2408.16647) <!-- paper:arxiv-2408-16647 --> | arXiv 2024 | — |
| [**DriveGPT4**: Interpretable End-to-end Autonomous Driving via Large Language Model](https://doi.org/10.1109/lra.2024.3440097) <!-- paper:drivegpt4 --> | IEEE RA-L 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://tonyxuqaq.github.io/projects/DriveGPT4/) |
| [**DriveLM**: Driving with Graph Visual Question Answering](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6870_ECCV_2024_paper.php) <!-- paper:drivelm --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/DriveLM?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/DriveLM) |
| [Driving Everywhere with Large Language Model Policy Adaptation](https://openaccess.thecvf.com/content/CVPR2024/html/Li_Driving_Everywhere_with_Large_Language_Model_Policy_Adaptation_CVPR_2024_paper.html) <!-- paper:llada --> | CVPR 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://boyiliee.github.io/llada/) |
| [Driving Style Alignment for LLM-powered Driver Agent](https://arxiv.org/abs/2403.11368) <!-- paper:arxiv-2403-11368 --> | arXiv 2024 | — |
| [Driving through the Concept Gridlock: Unraveling Explainability Bottlenecks in Automated Driving](https://openaccess.thecvf.com/content/WACV2024/html/Echterhoff_Driving_Through_the_Concept_Gridlock_Unraveling_Explainability_Bottlenecks_in_Automated_WACV_2024_paper.html) <!-- paper:arxiv-2310-16639 --> | WACV 2024 | — |
| [**DriVLMe**: Enhancing LLM-based Autonomous Driving Agents with Embodied and Social Experiences](https://arxiv.org/abs/2406.03008) <!-- paper:arxiv-2406-03008 --> | arXiv 2024 | — |
| [Editable Scene Simulation for Autonomous Driving via Collaborative LLM-Agents](https://openaccess.thecvf.com/content/CVPR2024/html/Wei_Editable_Scene_Simulation_for_Autonomous_Driving_via_Collaborative_LLM-Agents_CVPR_2024_paper.html) <!-- paper:arxiv-2402-05746 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/yifanlu0227/ChatSim?style=flat-square&logo=github&label=Stars)](https://github.com/yifanlu0227/ChatSim) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yifanlu0227.github.io/ChatSim/) |
| [GPT-4 Enhanced Multimodal Grounding for Autonomous Driving: Leveraging Cross-Modal Attention with Large Language Models](https://doi.org/10.1016/j.commtr.2023.100116) <!-- paper:arxiv-2312-03543 --> | Communications in Transportation Research 2024 | — |
| [**LangProp**: A code optimization framework using Large Language Models applied to driving](https://arxiv.org/abs/2401.10314) <!-- paper:arxiv-2401-10314 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/shuishida/LangProp?style=flat-square&logo=github&label=Stars)](https://github.com/shuishida/LangProp) |
| [Large Language Models Powered Context-aware Motion Prediction in Autonomous Driving](https://arxiv.org/abs/2403.11057) <!-- paper:arxiv-2403-11057 --> | arXiv 2024 | — |
| [**LimSim++**: A Closed-Loop Platform for Deploying Multimodal LLMs in Autonomous Driving](https://arxiv.org/abs/2402.01246) <!-- paper:arxiv-2402-01246 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/limsim-plus/) |
| [**LMDrive**: Closed-Loop End-to-End Driving with Large Language Models](https://openaccess.thecvf.com/content/CVPR2024/html/Shao_LMDrive_Closed-Loop_End-to-End_Driving_with_Large_Language_Models_CVPR_2024_paper.html) <!-- paper:lmdrive --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/opendilab/LMDrive?style=flat-square&logo=github&label=Stars)](https://github.com/opendilab/LMDrive) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://hao-shao.com/projects/lmdrive.html) |
| [Prompting Multi-Modal Tokens to Enhance End-to-End Autonomous Driving Imitation Learning with LLMs](https://arxiv.org/abs/2404.04869) <!-- paper:arxiv-2404-04869 --> | arXiv 2024 | — |
| [**RAG-Driver**: Generalisable Driving Explanations with Retrieval-Augmented In-Context Learning in Multi-Modal Large Language Model](https://arxiv.org/abs/2402.10828) <!-- paper:arxiv-2402-10828 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/YuanJianhao508/RAG-Driver?style=flat-square&logo=github&label=Stars)](https://github.com/YuanJianhao508/RAG-Driver) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yuanjianhao508.github.io/RAG-Driver/) |
| [Tokenize the World into Object-level Knowledge to Address Long-tail Events in Autonomous Driving](https://arxiv.org/abs/2407.00959) <!-- paper:arxiv-2407-00959 --> | arXiv 2024 | — |
| [**VLM-Auto**: VLM-based Autonomous Driving Assistant with Human-like Behavior and Understanding for Complex Road Scenes](https://arxiv.org/abs/2405.05885) <!-- paper:arxiv-2405-05885 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/ZionGo6/VLM-Auto?style=flat-square&logo=github&label=Stars)](https://github.com/ZionGo6/VLM-Auto) |
| [A Language Agent for Autonomous Driving](https://arxiv.org/abs/2311.10813) <!-- paper:arxiv-2311-10813 --> | arXiv 2023 | — |
| [**ADAPT**: Action-aware Driving Caption Transformer](https://doi.org/10.1109/icra48891.2023.10160326) <!-- paper:adapt --> | ICRA 2023 | [![GitHub stars](https://img.shields.io/github/stars/jxbbb/ADAPT?style=flat-square&logo=github&label=Stars)](https://github.com/jxbbb/ADAPT) |
| [Applications of Large Scale Foundation Models for Autonomous Driving](https://arxiv.org/abs/2311.12144) <!-- paper:arxiv-2311-12144 --> | arXiv 2023 | — |
| [**DRAMA**: Joint Risk Localization and Captioning in Driving](https://openaccess.thecvf.com/content/WACV2023/html/Malla_DRAMA_Joint_Risk_Localization_and_Captioning_in_Driving_WACV_2023_paper.html) <!-- paper:arxiv-2209-10767 --> | WACV 2023 | — |
| [Drive as You Speak: Enabling Human-Like Interaction with Large Language Models in Autonomous Vehicles](https://arxiv.org/abs/2309.10228) <!-- paper:arxiv-2309-10228 --> | arXiv 2023 | — |
| [Drive Like a Human: Rethinking Autonomous Driving with Large Language Models](https://arxiv.org/abs/2307.07162) <!-- paper:arxiv-2307-07162 --> | arXiv 2023 | — |
| [Driving with LLMs: Fusing Object-Level Vector Modality for Explainable Autonomous Driving](https://arxiv.org/abs/2310.01957) <!-- paper:arxiv-2310-01957 --> | arXiv 2023 | — |
| [Evaluation of Large Language Models for Decision Making in Autonomous Driving](https://arxiv.org/abs/2312.06351) <!-- paper:arxiv-2312-06351 --> | arXiv 2023 | — |
| [**GPT-Driver**: Learning to Drive with GPT](https://arxiv.org/abs/2310.01415) <!-- paper:gpt-driver --> | NeurIPS Workshop 2023 | [![GitHub stars](https://img.shields.io/github/stars/PointsCoder/GPT-Driver?style=flat-square&logo=github&label=Stars)](https://github.com/PointsCoder/GPT-Driver) |
| [**HiLM-D**: Enhancing MLLMs with Multi-Scale High-Resolution Details for Autonomous Driving](https://arxiv.org/abs/2309.05186) <!-- paper:arxiv-2309-05186 --> | arXiv 2023 | — |
| [Human-Centric Autonomous Systems With LLMs for User Command Reasoning](https://arxiv.org/abs/2311.08206) <!-- paper:arxiv-2311-08206 --> | arXiv 2023 | — |
| [**LanguageMPC**: Large Language Models as Decision Makers for Autonomous Driving](https://arxiv.org/abs/2310.03026) <!-- paper:languagempc --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://sites.google.com/view/llm-mpc) |
| [**LLM-Assist**: Enhancing Closed-Loop Planning with Language-Based Reasoning](https://arxiv.org/abs/2401.00125) <!-- paper:arxiv-2401-00125 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://llmassist.github.io/) |
| [On the Road with GPT-4V(ision): Early Explorations of Visual-Language Model on Autonomous Driving](https://arxiv.org/abs/2311.05332) <!-- paper:arxiv-2311-05332 --> | arXiv 2023 | — |
| [Personalized Autonomous Driving with Large Language Models: Field Experiments](https://arxiv.org/abs/2312.09397) <!-- paper:arxiv-2312-09397 --> | arXiv 2023 | — |
| [Prospective Role of Foundation Models in Advancing Autonomous Vehicles](https://arxiv.org/abs/2405.02288) <!-- paper:arxiv-2405-02288 --> | arXiv 2023 | — |
| [Receive, Reason, and React: Drive as You Say with Large Language Models in Autonomous Vehicles](https://arxiv.org/abs/2310.08034) <!-- paper:arxiv-2310-08034 --> | arXiv 2023 | — |
| [**SurrealDriver**: Designing LLM-powered Generative Driver Agent Framework based on Human Drivers' Driving-thinking Data](https://arxiv.org/abs/2309.13193) <!-- paper:arxiv-2309-13193 --> | arXiv 2023 | — |
| [Towards Knowledge-driven Autonomous Driving](https://arxiv.org/abs/2312.04316) <!-- paper:arxiv-2312-04316 --> | arXiv 2023 | — |
| [Predicting the Driver's Focus of Attention: the DR(eye)VE Project](https://doi.org/10.1109/TPAMI.2018.2845370) <!-- paper:arxiv-1705-03854 --> | IEEE TPAMI 2019 | — |
| [**Talk2Car**: Taking Control of Your Self-Driving Car](https://aclanthology.org/D19-1215/) <!-- paper:talk2car --> | EMNLP-IJCNLP 2019 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://macchina-ai.cs.kuleuven.be/) |
| [Textual Explanations for Self-Driving Vehicles](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Jinkyu_Kim_Textual_Explanations_for_ECCV_2018_paper.php) <!-- paper:arxiv-1807-11546 --> | ECCV 2018 | [![GitHub stars](https://img.shields.io/github/stars/JinkyuKimUCB/explainable-deep-driving?style=flat-square&logo=github&label=Stars)](https://github.com/JinkyuKimUCB/explainable-deep-driving) |
<!-- topic-driving-paradigms-language-and-knowledge:end -->

<!-- topic-driving-paradigms-modular-and-end-to-end:start -->

<a name="topic-driving-paradigms-modular-and-end-to-end"></a>

### Modular, End-to-End and Hybrid Systems

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**AD-E2E-JEPA**: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving](https://arxiv.org/abs/2609.34085) <!-- paper:arxiv-2609-34085 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/HaoranZhuExplorer/AD-E2E-JEPA?style=flat-square&logo=github&label=Stars)](https://github.com/HaoranZhuExplorer/AD-E2E-JEPA) |
| [**CodeWAM**: A Code World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.32483) <!-- paper:arxiv-2611-32483 --> | arXiv 2026 | — |
| [**Drive-JEPA**: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving](https://arxiv.org/abs/2601.22032) <!-- paper:arxiv-2601-22032 --> | arXiv 2026 | — |
| [**Latent-WAM++**: Shaping World and Action Representations for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.10632) <!-- paper:arxiv-2611-10632 --> | arXiv 2026 | — |
| [**Latent-WAM**: Latent World Action Modeling for End-to-End Autonomous Driving](https://arxiv.org/abs/2603.24581) <!-- paper:arxiv-2603-24581 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/yukki555/Latent-WAM?style=flat-square&logo=github&label=Stars)](https://github.com/yukki555/Latent-WAM) |
| [**ManeuverFlow**: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving](https://arxiv.org/abs/2610.13409) <!-- paper:arxiv-2610-13409 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/wyh-autonomy/maneuverflow?style=flat-square&logo=github&label=Stars)](https://github.com/wyh-autonomy/maneuverflow) |
| [**PlanWAM**: Planning-Shaped Future Representations for End-to-End Autonomous Driving](https://arxiv.org/abs/2610.11382) <!-- paper:arxiv-2610-11382 --> | arXiv 2026 | — |
| [**RiSE-Drive**: Risk-Sensitive Long-Horizon Candidate Evaluation for End-to-End Autonomous Driving](https://doi.org/10.1145/3767308.3836337) <!-- paper:arxiv-2611-13790 --> | ACM MM 2026 | — |
| [**RoXDrive**: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts](https://arxiv.org/abs/2609.36851) <!-- paper:arxiv-2609-36851 --> | arXiv 2026 | — |
| [**SimWAM**: A Simple World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2608.07468) <!-- paper:arxiv-2608-07468 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/H-EmbodVis/SimWAM?style=flat-square&logo=github&label=Stars)](https://github.com/H-EmbodVis/SimWAM) |
| [**SV-WAM**: An Efficient Surround-View World-Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2609.03602) <!-- paper:arxiv-2609-03602 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://jinyangwang427.github.io/SV-WAM/) |
| [**V2X-WAM**: A Cooperative World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2609.37098) <!-- paper:arxiv-2609-37098 --> | arXiv 2026 | — |
| [**CorrectAD**: A Self-Correcting Agentic System to Improve End-to-end Planning in Autonomous Driving](https://arxiv.org/abs/2511.13297) <!-- paper:arxiv-2511-13297 --> | arXiv 2025 | — |
| [Drive&amp;Gen: Co-Evaluating End-to-End Driving and Video Generation Models](https://arxiv.org/abs/2510.06209) <!-- paper:arxiv-2510-06209 --> | arXiv 2025 | — |
| [**LORD**: Large Models based Opposite Reward Design for Autonomous Driving](https://openaccess.thecvf.com/content/WACV2025/html/Ye_LORD_Large_Models_Based_Opposite_Reward_Design_for_Autonomous_Driving_WACV_2025_paper.html) <!-- paper:arxiv-2403-18965 --> | WACV 2025 | — |
| [Navigation-Guided Sparse Scene Representation for End-to-End Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2025/hash/47cf6de08432fb54ffd6b44fc1260413-Abstract-Conference.html) <!-- paper:arxiv-2409-18341 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/PeidongLi/SSR?style=flat-square&logo=github&label=Stars)](https://github.com/PeidongLi/SSR) |
| [**TeraSim-World**: Worldwide Safety-Critical Data Synthesis for End-to-End Autonomous Driving](https://arxiv.org/abs/2509.13164) <!-- paper:arxiv-2509-13164 --> | arXiv 2025 | — |
| [**UniUGP**: Unifying Understanding, Generation, and Planing For End-to-end Autonomous Driving](https://arxiv.org/abs/2512.09864) <!-- paper:arxiv-2512-09864 --> | arXiv 2025 | — |
| [**DME-Driver**: Integrating Human Decision Logic and 3D Scene Perception in Autonomous Driving](https://arxiv.org/abs/2401.03641) <!-- paper:arxiv-2401-03641 --> | arXiv 2024 | — |
| [Embodied Understanding of Driving Scenarios](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7908_ECCV_2024_paper.php) <!-- paper:arxiv-2403-04593 --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/ELM?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/ELM) |
| [Forging Vision Foundation Models for Autonomous Driving: Challenges, Methodologies, and Opportunities](https://arxiv.org/abs/2401.08045) <!-- paper:arxiv-2401-08045 --> | arXiv 2024 | — |
| [Unleashing Generalization of End-to-End Autonomous Driving with Controllable Long Video Generation](https://arxiv.org/abs/2406.01349) <!-- paper:arxiv-2406-01349 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://westlake-autolab.github.io/delphi.github.io/) |
| [**VLP**: Vision Language Planning for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Pan_VLP_Vision_Language_Planning_for_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2401-05577 --> | CVPR 2024 | — |
| [Addressing Limitations of State-Aware Imitation Learning for Autonomous Driving](https://arxiv.org/abs/2310.20650) <!-- paper:arxiv-2310-20650 --> | arXiv 2023 | — |
| [Can you text what is happening? Integrating pre-trained language encoders into trajectory prediction models for autonomous driving](https://arxiv.org/abs/2309.05282) <!-- paper:arxiv-2309-05282 --> | arXiv 2023 | — |
| [Drive Anywhere: Generalizable End-to-end Autonomous Driving with Multi-modal Foundation Models](https://arxiv.org/abs/2310.17642) <!-- paper:arxiv-2310-17642 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drive-anywhere.github.io/) |
| [Language Prompt for Autonomous Driving](https://arxiv.org/abs/2309.04379) <!-- paper:arxiv-2309-04379 --> | arXiv 2023 | — |
| [Planning-oriented Autonomous Driving (**UniAD**)](https://openaccess.thecvf.com/content/CVPR2023/html/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.html) <!-- paper:arxiv-2212-10156 --> | CVPR 2023 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/UniAD?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/UniAD) |
| [**Talk2BEV**: Language-enhanced Bird's-eye View Maps for Autonomous Driving](https://arxiv.org/abs/2310.02251) <!-- paper:arxiv-2310-02251 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/llmbev/talk2bev?style=flat-square&logo=github&label=Stars)](https://github.com/llmbev/talk2bev) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://llmbev.github.io/talk2bev/) |
| [**VAD**: Vectorized Scene Representation for Efficient Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_VAD_Vectorized_Scene_Representation_for_Efficient_Autonomous_Driving_ICCV_2023_paper.html) <!-- paper:arxiv-2303-12077 --> | ICCV 2023 | [![GitHub stars](https://img.shields.io/github/stars/hustvl/VAD?style=flat-square&logo=github&label=Stars)](https://github.com/hustvl/VAD) |
| [Grounding Human-to-Vehicle Advice for Self-driving Vehicles](https://openaccess.thecvf.com/content_CVPR_2019/html/Kim_Grounding_Human-To-Vehicle_Advice_for_Self-Driving_Vehicles_CVPR_2019_paper.html) <!-- paper:arxiv-1911-06978 --> | CVPR 2019 | — |
<!-- topic-driving-paradigms-modular-and-end-to-end:end -->

<!-- category-driving-paradigms:end -->

<!-- category-vehicle-dynamics:start -->

<!-- intro-vehicle-dynamics:start -->

<a name="category-vehicle-dynamics"></a>

## ⚙️ Vehicle State Estimation and Dynamics · 4

State and parameter estimation, tire–road interaction, friction, stability and vehicle dynamics models.

<!-- intro-vehicle-dynamics:end -->

<!-- topic-vehicle-dynamics-tire-road-interaction:start -->

<a name="topic-vehicle-dynamics-tire-road-interaction"></a>

### Tire–Road Interaction and Friction

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Road friction coefficient estimation under low longitudinal, lateral and combined excitation](https://doi.org/10.1016/j.conengprac.2023.105742) <!-- paper:doi-10-1016-j-conengprac-2023-105742 --> | Control Engineering Practice 2024 | — |
| [Research on the Estimation Method of Road Friction Coefficient Ahead Based on Point Cloud Reflection Properties](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154033084921009086)<br>基于点云反射特性的前方道路附着系数估计方法研究 <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-10-011 --> | 汽车工程 2024 | — |
<!-- topic-vehicle-dynamics-tire-road-interaction:end -->

<!-- topic-vehicle-dynamics-states-and-dynamics:start -->

<a name="topic-vehicle-dynamics-states-and-dynamics"></a>

### Vehicle State Estimation and Dynamics Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Four-Wheeled Vehicle Sideslip Angle Estimation: A Machine Learning-Based Technique for Real-Time Virtual Sensor Development](https://doi.org/10.3390/app14031036) <!-- paper:doi-10-3390-app14031036 --> | Applied Sciences 2024 | — |
| [Nonlinear Robust Fusion Estimation of Centroid Sideslip Angle and Tire Lateral Forces for Four-wheel-drive Electric Vehicles](https://qikan.cmes.org/zgjxgc/CN/abstract/abstract66142.shtml)<br>四轮驱动电动汽车质心侧偏角与轮胎侧向力非线性鲁棒融合估计 <!-- paper:doi-10-3969-j-issn-1004-132x-2022-22-004 --> | 中国机械工程 2022 | — |
<!-- topic-vehicle-dynamics-states-and-dynamics:end -->

<!-- category-vehicle-dynamics:end -->

<!-- category-physics-informed:start -->

<!-- intro-physics-informed:start -->

<a name="category-physics-informed"></a>

## 🧠 Physics-Informed and Hybrid Learning · 8

Physics-informed learning, differentiable dynamics, neural differential equations, Koopman operators and learned residuals.

<!-- intro-physics-informed:end -->

<!-- topic-physics-informed-physics-informed-models:start -->

<a name="topic-physics-informed-physics-informed-models"></a>

### Physics-Informed Networks and Neural Dynamics

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Physics-informed adaptive deep Koopman operator modeling for autonomous vehicle dynamics](https://doi.org/10.1016/j.aei.2025.104274) <!-- paper:doi-10-1016-j-aei-2025-104274 --> | Advanced Engineering Informatics 2026 | — |
| [Deep Dynamics: Vehicle Dynamics Modeling With a Physics-Constrained Neural Network for Autonomous Racing](https://doi.org/10.1109/lra.2024.3388847) <!-- paper:arxiv-2312-04374 --> | IEEE RA-L 2024 | [![GitHub stars](https://img.shields.io/github/stars/linklab-uva/deep-dynamics?style=flat-square&logo=github&label=Stars)](https://github.com/linklab-uva/deep-dynamics) |
| [**EV-PINN**: A Physics-Informed Neural Network for Predicting Electric Vehicle Dynamics](https://arxiv.org/abs/2411.14691) <!-- paper:arxiv-2411-14691 --> | arXiv 2024 | — |
| [Vehicle single track modeling using physics guided neural differential equations](https://arxiv.org/abs/2403.11648) <!-- paper:arxiv-2403-11648 --> | arXiv 2024 | — |
<!-- topic-physics-informed-physics-informed-models:end -->

<!-- topic-physics-informed-hybrid-and-residual:start -->

<a name="topic-physics-informed-hybrid-and-residual"></a>

### Physics–Data Hybrid and Residual Learning

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Physics-guided online adaptive vehicle dynamics modeling via decoupled residual learning](https://doi.org/10.1177/09544070261463672) <!-- paper:doi-10-1177-09544070261463672 --> | Proc. IMechE Part D 2026 | — |
| [A hybrid physics-data driven approach for vehicle dynamics state estimation](https://www.sciencedirect.com/science/article/abs/pii/S0888327024011488) <!-- paper:doi-10-1016-j-ymssp-2024-112249 --> | Mechanical Systems and Signal Processing 2025 | — |
| [Moving-Window Integrated Physics-Data-Based Modeling of Four-Wheel Vehicle Lateral Dynamics](https://doi.org/10.1007/s42154-024-00327-7) <!-- paper:doi-10-1007-s42154-024-00327-7 --> | Automotive Innovation 2025 | — |
| [Uncertainty-Aware Hybrid Machine Learning in Virtual Sensors for Vehicle Sideslip Angle Estimation](https://doi.org/10.1109/iv64158.2025.11097574) <!-- paper:doi-10-1109-iv64158-2025-11097574 --> | IEEE IV 2025 | — |
<!-- topic-physics-informed-hybrid-and-residual:end -->

<!-- category-physics-informed:end -->

<!-- category-world-model:start -->

<!-- intro-world-model:start -->

<a name="category-world-model"></a>

## 🌍 World Models for Autonomous Driving · 269

Driving-scene prediction and generation in video, occupancy, BEV, 3D/4D geometry and learned latent states.

<!-- intro-world-model:end -->

<!-- topic-world-model-physics-aware:start -->

<a name="topic-world-model-physics-aware"></a>

### Physics-Aware World Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Directional Pullback Regularization for Long-Horizon Rollout of Latent World Models in Autonomous Driving](https://arxiv.org/abs/2610.16139) <!-- paper:arxiv-2610-16139 --> | arXiv 2026 | — |
| [Ego-Dynamics-Augmented World Model for Autonomous Driving with Zero-Shot Cross-Embodiment Adaptation](https://arxiv.org/abs/2607.13410) <!-- paper:arxiv-2607-13410 --> | arXiv 2026 | — |
| [**GenieDrive**: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html) <!-- paper:genie-drive --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/mr-d-self-driving/geniedrive?style=flat-square&logo=github&label=Stars)](https://github.com/mr-d-self-driving/geniedrive) |
| [Kinematics-Aware Latent World Models for Data-Efficient Autonomous Driving](https://arxiv.org/abs/2603.07264) <!-- paper:arxiv-2603-07264 --> | arXiv 2026 | — |
| [Toward Physically Consistent Driving Video World Models under Challenging Trajectories](https://arxiv.org/abs/2603.24506) <!-- paper:arxiv-2603-24506 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wm-research.github.io/PhyGenesis/) |
| [Vehicle Dynamics Embedded World Models for Autonomous Driving](https://doi.org/10.1109/tits.2025.3629083) <!-- paper:arxiv-2512-02417 --> | IEEE T-ITS 2026 | — |
<!-- topic-world-model-physics-aware:end -->

<!-- topic-world-model-model-based-rl:start -->

<a name="topic-world-model-model-based-rl"></a>

### Model-Based Reinforcement Learning

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**CoIRL-AD**: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving](https://proceedings.mlr.press/v306/zheng26z.html) <!-- paper:arxiv-2510-12560 --> | ICML 2026 | [![GitHub stars](https://img.shields.io/github/stars/SEU-zxj/CoIRL-AD?style=flat-square&logo=github&label=Stars)](https://github.com/SEU-zxj/CoIRL-AD) |
| [Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving](https://arxiv.org/abs/2605.21139) <!-- paper:arxiv-2605-21139 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wuyang98.github.io/CoPhy/) |
| [**DreamerAD**: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving](https://arxiv.org/abs/2603.24587) <!-- paper:arxiv-2603-24587 --> | arXiv 2026 | — |
| [Residual-Guided Lightweight Reinforcement Learning for Risk-Aware Trajectory Selection with a Frozen World Model](https://arxiv.org/abs/2611.22998) <!-- paper:arxiv-2611-22998 --> | arXiv 2026 | — |
| [**AD-R1**: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving with Impartial World Models](https://arxiv.org/abs/2511.20325) <!-- paper:arxiv-2511-20325 --> | arXiv 2025 | — |
| [**AdaWM**: Adaptive World Model based Planning for Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d4c745dcbaf8ef0d7e145754e31b1516-Abstract-Conference.html) <!-- paper:arxiv-2501-13072 --> | ICLR 2025 | — |
| [**Raw2Drive**: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c2915bc5961edb04e209a524ec167522-Abstract-Conference.html) <!-- paper:arxiv-2505-16394 --> | NeurIPS 2025 | — |
| [**VLM-SAFE**: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving](https://arxiv.org/abs/2505.16377) <!-- paper:arxiv-2505-16377 --> | arXiv 2025 | — |
| [**WorldRFT**: Latent World Model Planning with Reinforcement Fine-Tuning for Autonomous Driving](https://arxiv.org/abs/2512.19133) <!-- paper:arxiv-2512-19133 --> | arXiv 2025 | — |
| [**Think2Drive**: Efficient Reinforcement Learning by Thinking with Latent World Model for Autonomous Driving (in CARLA-v2)](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6129_ECCV_2024_paper.php) <!-- paper:think2drive --> | ECCV 2024 | — |
| [Recurrent World Models Facilitate Policy Evolution (**RWM**)](https://proceedings.neurips.cc/paper_files/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) <!-- paper:world-models --> | NeurIPS 2018 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://worldmodels.github.io/) |
<!-- topic-world-model-model-based-rl:end -->

<!-- topic-world-model-planning-with-world-models:start -->

<a name="topic-world-model-planning-with-world-models"></a>

### World Models for Planning

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**GraphWorld**: Long-Horizon Planning with World Models for End-to-End Autonomous Driving](https://arxiv.org/abs/2606.16274) <!-- paper:arxiv-2606-16274 --> | arXiv 2026 | — |
| [Latent Chain-of-Thought World Modeling for End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Tan_Latent_Chain-of-Thought_World_Modeling_for_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:latent-cot-drive --> | CVPR 2026 | — |
| [**PLAN-S**: Bridging Planning with Latent Style Dynamics for Autonomous Driving World Models](https://arxiv.org/abs/2606.06014) <!-- paper:arxiv-2606-06014 --> | arXiv 2026 | — |
| [**SAFER**: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving](https://arxiv.org/abs/2611.20107) <!-- paper:arxiv-2611-20107 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://ys-qu.github.io/safer-website/) |
| [**UniDrive-WM**: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://eccv.ecva.net/virtual/2026/poster/4081) <!-- paper:unidrive-wm --> | ECCV 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://unidrive-wm.github.io/UniDrive-WM/) |
| [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) <!-- paper:drive-occworld --> | AAAI 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drive-occworld.github.io/) |
| [**DrivingGPT**: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_DrivingGPT_Unifying_Driving_World_Modeling_and_Planning_with_Multi-modal_Autoregressive_ICCV_2025_paper.html) <!-- paper:arxiv-2412-18607 --> | ICCV 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://rogerchern.github.io/DrivingGPT/) |
| [Vision-Centric 4D Occupancy Forecasting and Planning via Implicit Residual World Models](https://arxiv.org/abs/2510.16729) <!-- paper:arxiv-2510-16729 --> | arXiv 2025 | — |
| [**World4Drive**: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_World4Drive_End-to-End_Autonomous_Driving_via_Intention-aware_Physical_Latent_World_Model_ICCV_2025_paper.html) <!-- paper:world4drive --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/ucaszyp/World4Drive?style=flat-square&logo=github&label=Stars)](https://github.com/ucaszyp/World4Drive) |
| [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving (**Drive-WM**)](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) <!-- paper:drive-wm --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/BraveGroup/Drive-WM?style=flat-square&logo=github&label=Stars)](https://github.com/BraveGroup/Drive-WM) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drive-wm.github.io/) |
| [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) <!-- paper:arxiv-2406-10714 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://arunbalajeev.github.io/world_models_planning/world_model_paper.html) |
<!-- topic-world-model-planning-with-world-models:end -->

<!-- topic-world-model-action-conditioned:start -->

<a name="topic-world-model-action-conditioned"></a>

### Action-Conditioned World Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**ActWorld-JEPA**: Action-Conditioned JEPA World Models Meet Latent Planning for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.16579) <!-- paper:arxiv-2611-16579 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/adept-thu/ActWorld-JEPA?style=flat-square&logo=github&label=Stars)](https://github.com/adept-thu/ActWorld-JEPA) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://adept-thu.github.io/ActWorld-JEPA/) |
| [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) <!-- paper:arxiv-2611-24840 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/binayksingh/does-action-matter?style=flat-square&logo=github&label=Stars)](https://github.com/binayksingh/does-action-matter) |
| [**ACT-Bench**: Towards Action Controllable World Models for Autonomous Driving](https://arxiv.org/abs/2412.05337) <!-- paper:arxiv-2412-05337 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/turingmotors/ACT-Bench?style=flat-square&logo=github&label=Stars)](https://github.com/turingmotors/ACT-Bench) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://turingmotors.github.io/actbench/) |
| [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a066fb44f2fe0d36cf740c873b8890-Abstract-Conference.html) <!-- paper:vista --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/Vista?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/Vista) |
<!-- topic-world-model-action-conditioned:end -->

<!-- topic-world-model-bev-and-occupancy:start -->

<a name="topic-world-model-bev-and-occupancy"></a>

### BEV and Occupancy World Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**CascadeOcc**: Rethinking 3D Occupancy World Models with Cascaded VQ Representations](https://arxiv.org/abs/2606.27644) <!-- paper:arxiv-2606-27644 --> | arXiv 2026 | — |
| [Do Occupancy World Models Really Follow Actions?](https://arxiv.org/abs/2611.32029) <!-- paper:arxiv-2611-32029 --> | arXiv 2026 | — |
| [**GeoTex**: Geometry-as-Texture Encoding and History-Grounded 4D Occupancy Forecasting](https://arxiv.org/abs/2611.33693) <!-- paper:arxiv-2611-33693 --> | arXiv 2026 | — |
| [**InfraWorld**: Motion-Aware World Modeling for Roadside 4D Occupancy Forecasting](https://arxiv.org/abs/2610.14544) <!-- paper:arxiv-2610-14544 --> | arXiv 2026 | — |
| [**MemAnchorWorld**: A Sparse World Model with Horizon-Conditioned Memory Retrieval for Autonomous Driving](https://arxiv.org/abs/2611.32745) <!-- paper:arxiv-2611-32745 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://memanchorworld.github.io/) |
| [**OccWAM**: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching](https://arxiv.org/abs/2610.17688) <!-- paper:arxiv-2610-17688 --> | arXiv 2026 | — |
| [**OWMDrive**: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model](https://arxiv.org/abs/2606.30421) <!-- paper:arxiv-2606-30421 --> | arXiv 2026 | — |
| [**ResWorld**: Temporal Residual World Model for End-to-End Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0b6df1a973b82b3cf7fadca6c387ae5a-Abstract-Conference.html) <!-- paper:arxiv-2602-10884 --> | ICLR 2026 | [![GitHub stars](https://img.shields.io/github/stars/mengtan00/ResWorld?style=flat-square&logo=github&label=Stars)](https://github.com/mengtan00/ResWorld.git) |
| [**ShoWorld**: Shape-Faithful Multi-Hypothesis Occupancy World Model](https://arxiv.org/abs/2611.24457) <!-- paper:arxiv-2611-24457 --> | arXiv 2026 | — |
| [**UniCORN**: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving](https://arxiv.org/abs/2612.05416) <!-- paper:arxiv-2612-05416 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://metarobo.github.io/UniCORN/) |
| [**VISA**: VLM-Guided Instance Semantic Auditing for 3D Occupancy World Models](https://arxiv.org/abs/2606.13460) <!-- paper:arxiv-2606-13460 --> | arXiv 2026 | — |
| [$I^{2}$-World: Intra-Inter Tokenization for Efficient Dynamic 4D Scene Forecasting](https://arxiv.org/abs/2507.09144) <!-- paper:arxiv-2507-09144 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/lzzzzzm/II-World?style=flat-square&logo=github&label=Stars)](https://github.com/lzzzzzm/II-World) |
| [Aligned Delta-Triplane Transformers as Occupancy World Models](https://arxiv.org/abs/2503.07338) <!-- paper:arxiv-2503-07338 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/kyoran/ADTT?style=flat-square&logo=github&label=Stars)](https://github.com/kyoran/ADTT) |
| [**DiVE**: Efficient Multi-View Driving Scenes Generation Based on Video Diffusion Transformer](https://arxiv.org/abs/2504.19614) <!-- paper:arxiv-2504-19614 --> | arXiv 2025 | — |
| [**DynamicCity**: Large-Scale 4D Occupancy Generation from Dynamic Scenes](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6506964d22ede4d36adae956e6a9919a-Abstract-Conference.html) <!-- paper:arxiv-2410-18084 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/3DTopia/DynamicCity?style=flat-square&logo=github&label=Stars)](https://github.com/3DTopia/DynamicCity) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://dynamic-city.github.io/) |
| [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://openaccess.thecvf.com/content/ICCV2025/html/Li_End-to-End_Driving_with_Online_Trajectory_Evaluation_via_BEV_World_Model_ICCV_2025_paper.html) <!-- paper:arxiv-2504-01941 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/liyingyanUCAS/WoTE?style=flat-square&logo=github&label=Stars)](https://github.com/liyingyanUCAS/WoTE) |
| [**GaussianWorld**: Gaussian World Model for Streaming 3D Occupancy Prediction](https://openaccess.thecvf.com/content/CVPR2025/html/Zuo_GaussianWorld_Gaussian_World_Model_for_Streaming_3D_Occupancy_Prediction_CVPR_2025_paper.html) <!-- paper:arxiv-2412-10373 --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/zuosc19/GaussianWorld?style=flat-square&logo=github&label=Stars)](https://github.com/zuosc19/GaussianWorld) |
| [**OccProphet**: Pushing Efficiency Frontier of Camera-Only 4D Occupancy Forecasting with Observer-Forecaster-Refiner Framework](https://arxiv.org/abs/2502.15180) <!-- paper:arxiv-2502-15180 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/JLChen-C/OccProphet?style=flat-square&logo=github&label=Stars)](https://github.com/JLChen-C/OccProphet) |
| [**OmniGen**: Unified Multimodal Sensor Generation for Autonomous Driving](https://arxiv.org/abs/2512.14225) <!-- paper:arxiv-2512-14225 --> | arXiv 2025 | — |
| [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9c979c7a7bcc6a791c3b492697f97e1e-Abstract-Conference.html) <!-- paper:arxiv-2502-07309 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/getterupper/PreWorld?style=flat-square&logo=github&label=Stars)](https://github.com/getterupper/PreWorld) |
| [**SparseWorld-TC**: Trajectory-Conditioned Sparse Occupancy World Model](https://arxiv.org/abs/2511.22039) <!-- paper:arxiv-2511-22039 --> | arXiv 2025 | — |
| [**SparseWorld**: A Flexible, Adaptive, and Efficient 4D Occupancy World Model Powered by Sparse and Dynamic Queries](https://arxiv.org/abs/2510.17482) <!-- paper:arxiv-2510-17482 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/MSunDYY/SparseWorld?style=flat-square&logo=github&label=Stars)](https://github.com/MSunDYY/SparseWorld) |
| [**UniScene**: Unified Occupancy-centric Driving Scene Generation](https://openaccess.thecvf.com/content/CVPR2025/html/Li_UniScene_Unified_Occupancy-centric_Driving_Scene_Generation_CVPR_2025_paper.html) <!-- paper:arxiv-2412-05435 --> | CVPR 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://arlo0o.github.io/uniscene/) |
| [An Efficient Occupancy World Model via Decoupled Dynamic Flow and Image-assisted Training](https://arxiv.org/abs/2412.13772) <!-- paper:arxiv-2412-13772 --> | arXiv 2024 | — |
| [**BEVWorld**: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) <!-- paper:arxiv-2407-05679 --> | arXiv 2024 | — |
| [**CarFormer**: Self-Driving with Learned Object-Centric Representations](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/753_ECCV_2024_paper.php) <!-- paper:arxiv-2407-15843 --> | ECCV 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://kuis-ai.github.io/CarFormer/) |
| [**DOME**: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) <!-- paper:arxiv-2410-10429 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://gusongen.github.io/DOME) |
| [**DriveWorld**: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Min_DriveWorld_4D_Pre-trained_Scene_Understanding_via_World_Models_for_Autonomous_CVPR_2024_paper.html) <!-- paper:arxiv-2405-04390 --> | CVPR 2024 | — |
| [**OccLLaMA**: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) <!-- paper:arxiv-2409-03272 --> | arXiv 2024 | — |
| [**OccSora**: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) <!-- paper:occsora --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/wzzheng/OccSora?style=flat-square&logo=github&label=Stars)](https://github.com/wzzheng/OccSora) |
| [**OccWorld**: Learning a 3D Occupancy World Model for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) <!-- paper:occworld --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/wzzheng/OccWorld?style=flat-square&logo=github&label=Stars)](https://github.com/wzzheng/OccWorld) |
| [Panacea: Panoramic and Controllable Video Generation for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Wen_Panacea_Panoramic_and_Controllable_Video_Generation_for_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2311-16813 --> | CVPR 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://panacea-ad.github.io/) |
| [**RenderWorld**: World Model with Self-Supervised 3D Label](https://arxiv.org/abs/2409.11356) <!-- paper:arxiv-2409-11356 --> | arXiv 2024 | — |
| [**UnO**: Unsupervised Occupancy Fields for Perception and Forecasting](https://arxiv.org/abs/2406.08691) <!-- paper:arxiv-2406-08691 --> | arXiv 2024 | — |
| [**WoVoGen**: World Volume-aware Diffusion for Controllable Multi-camera Driving Scene Generation](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10410_ECCV_2024_paper.php) <!-- paper:wovogen --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/LogosIntelligenceLab/WoVoGen?style=flat-square&logo=github&label=Stars)](https://github.com/LogosIntelligenceLab/WoVoGen) |
| [**OccNeRF**: Advancing 3D Occupancy Prediction in LiDAR-Free Environments](https://arxiv.org/abs/2312.09243) <!-- paper:arxiv-2312-09243 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/LinShan-Bin/OccNeRF?style=flat-square&logo=github&label=Stars)](https://github.com/LinShan-Bin/OccNeRF) |
| [**UniWorld**: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) <!-- paper:arxiv-2308-07234 --> | arXiv 2023 | — |
<!-- topic-world-model-bev-and-occupancy:end -->

<!-- topic-world-model-three-and-four-dimensional:start -->

<a name="topic-world-model-three-and-four-dimensional"></a>

### 3D and 4D World Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update](https://arxiv.org/abs/2610.07031) <!-- paper:arxiv-2610-07031 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://liujiuming123.github.io/Artemis/) |
| [Beyond the Camera: A Tri-Modal Driving World Model for Future RGB, Thermal, and LiDAR Forecasting in Adverse Weather](https://arxiv.org/abs/2611.22669) <!-- paper:arxiv-2611-22669 --> | arXiv 2026 | — |
| [**Drive2Gauss**: FeedForward 4D Gaussian Reconstruction from Multimodal Generative Driving Videos](https://arxiv.org/abs/2610.26585) <!-- paper:arxiv-2610-26585 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://zttt04.github.io/Drive2Gauss_page/) |
| [**DriveRender**: Geometry-Grounded Autoregressive Generative Rendering for Driving Scenes](https://arxiv.org/abs/2611.40556) <!-- paper:arxiv-2611-40556 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://xujiayi777.github.io/DriveRender/) |
| [DriveWorld3D Evidence Constrained 3D World Modeling and Generative Simulation for Real-World Autonomous Driving](https://arxiv.org/abs/2610.22450) <!-- paper:arxiv-2610-22450 --> | arXiv 2026 | — |
| [**GaussianDWM++**: Language-Grounded 3D Gaussian Driving World Model for Unified Scene Understanding, Editing, and Multi-Modal Generation](https://arxiv.org/abs/2608.16234) <!-- paper:arxiv-2608-16234 --> | arXiv 2026 | — |
| [**GaussianDWM**: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_GaussianDWM_3D_Gaussian_Driving_World_Model_for_Unified_Scene_Understanding_CVPR_2026_paper.html) <!-- paper:arxiv-2512-23180 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/dtc111111/GaussianDWM?style=flat-square&logo=github&label=Stars)](https://github.com/dtc111111/GaussianDWM) |
| [**HERMES++**: Toward a Unified Driving World Model for 3D Scene Understanding and Generation](https://arxiv.org/abs/2604.28196) <!-- paper:arxiv-2604-28196 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://h-embodvis.github.io/HERMESV2/) |
| [Interpreting Driving World Models with Spatial Block-Sparse Features](https://arxiv.org/abs/2611.41523) <!-- paper:arxiv-2611-41523 --> | arXiv 2026 | — |
| [**LiSTAR**: Ray-Centric World Models for 4D LiDAR Sequences in Autonomous Driving](https://eccv.ecva.net/virtual/2026/poster/5672) <!-- paper:arxiv-2511-16049 --> | ECCV 2026 | [![GitHub stars](https://img.shields.io/github/stars/ocean-luna/LiSTAR?style=flat-square&logo=github&label=Stars)](https://github.com/ocean-luna/LiSTAR) |
| [**MagicDrive3D**: Controllable 3D Generation for Any-View Rendering in Street Scenes](https://openaccess.thecvf.com/content/WACV2026/html/Gao_MagicDrive3D_Controllable_3D_Generation_for_Any-View_Rendering_in_Street_Scenes_WACV_2026_paper.html) <!-- paper:arxiv-2405-14475 --> | WACV 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://flymin.github.io/magicdrive3d) |
| [One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding](https://arxiv.org/abs/2611.30007) <!-- paper:arxiv-2611-30007 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://minwoo0611.github.io/OneLatentWorld) |
| [**PanDWM**: Panoramic 4D Driving World Models](https://arxiv.org/abs/2611.19857) <!-- paper:arxiv-2611-19857 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://aigeeksgroup.github.io/PanDWM/) |
| [**RadarGen**: Automotive Radar Point Cloud Generation from Cameras](https://eccv.ecva.net/virtual/2026/poster/4188) <!-- paper:arxiv-2512-17897 --> | ECCV 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://radargen.github.io/) |
| [**U4D**: Uncertainty-Aware 4D World Modeling from LiDAR Sequences](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_U4D_Uncertainty-Aware_4D_World_Modeling_from_LiDAR_Sequences_CVPR_2026_paper.html) <!-- paper:arxiv-2512-02982 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/worldbench/U4D?style=flat-square&logo=github&label=Stars)](https://github.com/worldbench/U4D) |
| [**URL-Sim**: Unified and Regulated LiDAR Simulation for High-Fidelity Reconstruction of Dynamic Driving Scenes](https://arxiv.org/abs/2611.12932) <!-- paper:arxiv-2611-12932 --> | arXiv 2026 | — |
| [**WorldSplat**: Gaussian-Centric Feed-Forward 4D Scene Generation for Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6fa4a1def9d60b5bf6078e13c900c45c-Abstract-Conference.html) <!-- paper:arxiv-2509-23402 --> | ICLR 2026 | [![GitHub stars](https://img.shields.io/github/stars/xiaomi-research/worldsplat?style=flat-square&logo=github&label=Stars)](https://github.com/xiaomi-research/worldsplat) |
| [Xiaomi Auto World Model: A Joint World Model Integrating Reconstruction and Generation for Autonomous Driving](https://arxiv.org/abs/2605.18137) <!-- paper:arxiv-2605-18137 --> | arXiv 2026 | — |
| [4D Driving Scene Generation With Stereo Forcing](https://arxiv.org/abs/2509.20251) <!-- paper:arxiv-2509-20251 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://jiangxb98.github.io/PhiGensis/) |
| [**CoGen**: 3D Consistent Video Generation via Adaptive Conditioning for Autonomous Driving](https://arxiv.org/abs/2503.22231) <!-- paper:arxiv-2503-22231 --> | arXiv 2025 | — |
| [**DiST-4D**: Disentangled Spatiotemporal Diffusion with Metric Depth for 4D Driving Scene Generation](https://arxiv.org/abs/2503.15208) <!-- paper:arxiv-2503-15208 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://royalmelon0505.github.io/DiST-4D/) |
| [**DriveDreamer4D**: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_DriveDreamer4D_World_Models_Are_Effective_Data_Machines_for_4D_Driving_CVPR_2025_paper.html) <!-- paper:drivedreamer4d --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/GigaAI-research/DriveDreamer4D?style=flat-square&logo=github&label=Stars)](https://github.com/GigaAI-research/DriveDreamer4D) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivedreamer4d.github.io/) |
| [**GeoDrive**: 3D Geometry-Informed Driving World Model with Precise Action Control](https://arxiv.org/abs/2505.22421) <!-- paper:arxiv-2505-22421 --> | arXiv 2025 | — |
| [**HERMES**: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_HERMES_A_Unified_Self-Driving_World_Model_for_Simultaneous_3D_Scene_ICCV_2025_paper.html) <!-- paper:arxiv-2501-14729 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/LMD0311/HERMES?style=flat-square&logo=github&label=Stars)](https://github.com/LMD0311/HERMES) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lmd0311.github.io/HERMES/) |
| [Learning to Generate 4D LiDAR Sequences](https://arxiv.org/abs/2509.11959) <!-- paper:arxiv-2509-11959 --> | arXiv 2025 | — |
| [**LiDARCrafter**: Dynamic 4D World Modeling from LiDAR Sequences](https://arxiv.org/abs/2508.03692) <!-- paper:arxiv-2508-03692 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lidarcrafter.github.io/) |
| [**LSD-3D**: Large-Scale 3D Driving Scene Generation with Geometry Grounding](https://arxiv.org/abs/2508.19204) <!-- paper:arxiv-2508-19204 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://princeton-computational-imaging.github.io/LSD-3D/) |
| [**OpenTwinMap**: An Open-Source Digital Twin Generator for Urban Autonomous Driving](https://arxiv.org/abs/2511.21925) <!-- paper:arxiv-2511-21925 --> | arXiv 2025 | — |
| [Realistic and Controllable 3D Gaussian-Guided Object Editing for Driving Video Generation](https://arxiv.org/abs/2508.20471) <!-- paper:arxiv-2508-20471 --> | arXiv 2025 | — |
| [**ReconDreamer**: Crafting World Models for Driving Scene Reconstruction via Online Restoration](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_ReconDreamer_Crafting_World_Models_for_Driving_Scene_Reconstruction_via_Online_CVPR_2025_paper.html) <!-- paper:arxiv-2411-19548 --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/GigaAI-research/ReconDreamer?style=flat-square&logo=github&label=Stars)](https://github.com/GigaAI-research/ReconDreamer) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://recondreamer.github.io) |
| [**UniFuture**: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) <!-- paper:arxiv-2503-13587 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/dk-liang/UniFuture?style=flat-square&logo=github&label=Stars)](https://github.com/dk-liang/UniFuture) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://dk-liang.github.io/UniFuture/) |
| [**DrivingGaussian**: Composite Gaussian Splatting for Surrounding Dynamic Autonomous Driving Scenes](https://openaccess.thecvf.com/content/CVPR2024/html/Zhou_DrivingGaussian_Composite_Gaussian_Splatting_for_Surrounding_Dynamic_Autonomous_Driving_Scenes_CVPR_2024_paper.html) <!-- paper:arxiv-2312-07920 --> | CVPR 2024 | — |
| [**HoloDrive**: Holistic 2D-3D Multi-Modal Street Scene Generation for Autonomous Driving](https://arxiv.org/abs/2412.01407) <!-- paper:arxiv-2412-01407 --> | arXiv 2024 | — |
| [**InfiniCube**: Unbounded and Controllable Dynamic 3D Driving Scene Generation with World-Guided Video Models](https://arxiv.org/abs/2412.03934) <!-- paper:arxiv-2412-03934 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.nvidia.com/labs/toronto-ai/infinicube/) |
| [**LidarDM**: Generative LiDAR Simulation in a Generated World](https://arxiv.org/abs/2404.02903) <!-- paper:arxiv-2404-02903 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/vzyrianov/lidardm?style=flat-square&logo=github&label=Stars)](https://github.com/vzyrianov/lidardm) |
| [**MagicDrive**: Street View Generation with Diverse 3D Geometry Control](https://proceedings.iclr.cc/paper_files/paper/2024/hash/635351dc3d18116d1a44ca31592e2f9a-Abstract-Conference.html) <!-- paper:magicdrive --> | ICLR 2024 | [![GitHub stars](https://img.shields.io/github/stars/cure-lab/MagicDrive?style=flat-square&logo=github&label=Stars)](https://github.com/cure-lab/MagicDrive) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://gaoruiyuan.com/magicdrive/) |
| [**NeuRAD**: Neural Rendering for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Tonderski_NeuRAD_Neural_Rendering_for_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2311-15260 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/georghess/neurad-studio?style=flat-square&logo=github&label=Stars)](https://github.com/georghess/neurad-studio) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.zenseact.com/publications/neurad/) |
| [Neural Rendering based Urban Scene Reconstruction for Autonomous Driving](https://arxiv.org/abs/2402.06826) <!-- paper:arxiv-2402-06826 --> | arXiv 2024 | — |
| [Street Gaussians: Modeling Dynamic Urban Scenes with Gaussian Splatting](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/9243_ECCV_2024_paper.php) <!-- paper:arxiv-2401-01339 --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/zju3dv/street_gaussians?style=flat-square&logo=github&label=Stars)](https://github.com/zju3dv/street_gaussians) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://zju3dv.github.io/street_gaussians/) |
| [**TCLC-GS**: Tightly Coupled LiDAR-Camera Gaussian Splatting for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7983_ECCV_2024_paper.php) <!-- paper:arxiv-2404-02410 --> | ECCV 2024 | — |
| [Visual Point Cloud Forecasting enables Scalable Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Visual_Point_Cloud_Forecasting_enables_Scalable_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2312-17655 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/ViDAR?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/ViDAR) |
<!-- topic-world-model-three-and-four-dimensional:end -->

<!-- topic-world-model-video-generation:start -->

<a name="topic-world-model-video-generation"></a>

### Video Generation World Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**Adaptive-WAM**: Quality-Guided Early-Exit Planning from Intermediate Video-Diffusion Features](https://arxiv.org/abs/2608.06008) <!-- paper:arxiv-2608-06008 --> | arXiv 2026 | — |
| [**BadDreamer**: Transferable Backdoor Attacks against Video World Models for Autonomous Driving](https://arxiv.org/abs/2606.21172) <!-- paper:arxiv-2606-21172 --> | arXiv 2026 | — |
| [**BoschDreams-7V**: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving](https://arxiv.org/abs/2611.36334) <!-- paper:arxiv-2611-36334 --> | arXiv 2026 | — |
| [Breaking survivorship bias in driving world models](https://arxiv.org/abs/2611.11516) <!-- paper:arxiv-2611-11516 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://zihaosheng.github.io/NWM/) |
| [**CausalDrive**: Real-time Causal World Models for Autonomous Driving](https://eccv.ecva.net/virtual/2026/poster/3753) <!-- paper:arxiv-2606-15341 --> | ECCV 2026 | — |
| [**CoDrive**: Cross-Vehicle World-Consistent Video Generation with Precise Trajectory Control for Cooperative Driving](https://arxiv.org/abs/2609.34749) <!-- paper:arxiv-2609-34749 --> | arXiv 2026 | — |
| [**DeepSight**: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://proceedings.mlr.press/v306/zhang26gq.html) <!-- paper:paper-7c5e6131885b --> | ICML 2026 | — |
| [**DriveForge**: An Open Foundation for Multi-Camera Driving Video Synthesis and Real-Time Simulation](https://arxiv.org/abs/2612.03708) <!-- paper:arxiv-2612-03708 --> | arXiv 2026 | — |
| [**DriveLaW**: Unifying Planning and Video Generation in a Latent Driving World](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_DriveLaW_Unifying_Planning_and_Video_Generation_in_a_Latent_Driving_CVPR_2026_paper.html) <!-- paper:paper-52c10eb0191f --> | CVPR 2026 | — |
| [**DriveOddsBench**: Are Driving Video World Models Aligned with Real-World Odds?](https://arxiv.org/abs/2611.29275) <!-- paper:arxiv-2611-29275 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/hhjj233/DriveOddsBench?style=flat-square&logo=github&label=Stars)](https://github.com/hhjj233/DriveOddsBench) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://hhjj233.github.io/DriveOddsBench-page/) |
| [**DriveReferee**: Geometric Safety Verdicts Need Not Be Learned for Driving World-Action Models](https://arxiv.org/abs/2609.22762) <!-- paper:arxiv-2609-22762 --> | arXiv 2026 | — |
| [**FAR-Drive**: Frame-AutoRegressive Video Generation for Autonomous Driving](https://arxiv.org/abs/2603.14938) <!-- paper:arxiv-2603-14938 --> | arXiv 2026 | — |
| [**ForgeDrive**: Bidirectional Cross-Conditioning for Unified Visual-Action Generation in Autonomous Driving](https://arxiv.org/abs/2606.31226) <!-- paper:arxiv-2606-31226 --> | arXiv 2026 | — |
| [**GenLPO**: Generation-Informed Local Preference Optimization for Driving World Models](https://arxiv.org/abs/2611.38965) <!-- paper:arxiv-2611-38965 --> | arXiv 2026 | — |
| [**GenOne**: Generate Once, Render Multiple Views for Multi-Camera Driving Video Generation](https://arxiv.org/abs/2611.41524) <!-- paper:arxiv-2611-41524 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lty2226262.github.io/genone/) |
| [**GeoWAM**: Visual Geometry World Action Models for Autonomous Driving](https://arxiv.org/abs/2608.23486) <!-- paper:arxiv-2608-23486 --> | arXiv 2026 | — |
| [**GeoWorldAD**: Geometry World Action Model for Autonomous Driving](https://arxiv.org/abs/2607.17521) <!-- paper:arxiv-2607-17521 --> | arXiv 2026 | — |
| [Is Energy Guidance All You Need? Training-Free Norm Injection for Driving World Models](https://arxiv.org/abs/2607.10781) <!-- paper:arxiv-2607-10781 --> | arXiv 2026 | — |
| [Learning Agent-Centric Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2611.22880) <!-- paper:arxiv-2611-22880 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://agentworld-ad.github.io/) |
| [**MAD**: Motion Appearance Decoupling for efficient Driving World Models](https://openaccess.thecvf.com/content/CVPR2026/html/Rahimi_MAD_Motion_Appearance_Decoupling_for_efficient_Driving_World_Models_CVPR_2026_paper.html) <!-- paper:arxiv-2601-09452 --> | CVPR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://vita-epfl.github.io/MAD-World-Model/) |
| [Momentum: Persistent Dynamics for Video World Models](https://arxiv.org/abs/2610.23423) <!-- paper:arxiv-2610-23423 --> | arXiv 2026 | — |
| [**muSync-GS**: Physics-Synchronized Driving Video Synthesis for Weather and Geometric Road Hazards](https://arxiv.org/abs/2608.04412) <!-- paper:arxiv-2608-04412 --> | arXiv 2026 | — |
| [**OmniDrive**: An LLM-Choreographed Multi-Agent World Model with Unified Latent Co-Compression for Multi-View Driving Video Generation](https://arxiv.org/abs/2606.17536) <!-- paper:arxiv-2606-17536 --> | arXiv 2026 | — |
| [**ReWorld**: Representation Learning for World Action Models](https://arxiv.org/abs/2606.27504) <!-- paper:arxiv-2606-27504 --> | arXiv 2026 | — |
| [**ShareVerse**: Multi-Agent Consistent Video Generation for Shared World Modeling](https://arxiv.org/abs/2603.02697) <!-- paper:arxiv-2603-02697 --> | arXiv 2026 | — |
| [**SimVTA**: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models](https://arxiv.org/abs/2610.13781) <!-- paper:arxiv-2610-13781 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://opendrivelab.com/) |
| [**SWIFT**: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving](https://arxiv.org/abs/2611.23813) <!-- paper:arxiv-2611-23813 --> | arXiv 2026 | — |
| [**WA-JEPA**: Rethinking the Video JEPA Paradigm for World-Action Modeling in Autonomous Driving](https://arxiv.org/abs/2608.20974) <!-- paper:arxiv-2608-20974 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/AFARI-Research/WA-JEPA?style=flat-square&logo=github&label=Stars)](https://github.com/AFARI-Research/WA-JEPA) |
| [**WorldLens**: Full-Spectrum Evaluations of Driving World Models in Real World](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_WorldLens_Full-Spectrum_Evaluations_of_Driving_World_Models_in_Real_World_CVPR_2026_paper.html) <!-- paper:arxiv-2512-10958 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/worldbench/WorldLens?style=flat-square&logo=github&label=Stars)](https://github.com/worldbench/WorldLens) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://worldbench.github.io/worldlens) |
| [**X-World**: Controllable Ego-Centric Multi-Camera World Models for Scalable End-to-End Driving](https://arxiv.org/abs/2603.19979) <!-- paper:arxiv-2603-19979 --> | arXiv 2026 | — |
| [**AVD2**: Accident Video Diffusion for Accident Video Description](https://arxiv.org/abs/2502.14801) <!-- paper:arxiv-2502-14801 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://an-answer-tree.github.io/) |
| [**CVD-STORM**: Cross-View Video Diffusion with Spatial-Temporal Reconstruction Model for Autonomous Driving](https://arxiv.org/abs/2510.07944) <!-- paper:arxiv-2510-07944 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://sensetime-fvg.github.io/CVD-STORM) |
| [**FutureSightDrive**: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61466f2c7a87edfa5898665c70af0e90-Abstract-Conference.html) <!-- paper:arxiv-2505-17685 --> | NeurIPS 2025 | — |
| [**MagicDrive-V2**: High-Resolution Long Video Generation for Autonomous Driving with Adaptive Control](https://openaccess.thecvf.com/content/ICCV2025/html/Gao_MagicDrive-V2_High-Resolution_Long_Video_Generation_for_Autonomous_Driving_with_Adaptive_ICCV_2025_paper.html) <!-- paper:arxiv-2411-13807 --> | ICCV 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://gaoruiyuan.com/magicdrive-v2/) |
| [**MaskGWM**: A Generalizable Driving World Model with Video Mask Reconstruction](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_MaskGWM_A_Generalizable_Driving_World_Model_with_Video_Mask_Reconstruction_CVPR_2025_paper.html) <!-- paper:arxiv-2502-11663 --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/SenseTime-FVG/OpenDWM?style=flat-square&logo=github&label=Stars)](https://github.com/SenseTime-FVG/OpenDWM) |
| [**MiLA**: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) <!-- paper:arxiv-2503-15875 --> | arXiv 2025 | — |
| [**MoVieDrive**: Urban Scene Synthesis with Multi-Modal Multi-View Video Diffusion Transformer](https://arxiv.org/abs/2508.14327) <!-- paper:arxiv-2508-14327 --> | arXiv 2025 | — |
| [**OmniNWM**: Omniscient Driving Navigation World Models](https://arxiv.org/abs/2510.18313) <!-- paper:arxiv-2510-18313 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://arlo0o.github.io/OmniNWM/) |
| [Orbis: Overcoming Challenges of Long-Horizon Prediction in Driving World Models](https://arxiv.org/abs/2507.13162) <!-- paper:arxiv-2507-13162 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lmb-freiburg.github.io/orbis.github.io/) |
| [Other Vehicle Trajectories Are Also Needed: A Driving World Model Unifies Ego-Other Vehicle Trajectories in Video Latent Space](https://arxiv.org/abs/2503.09215) <!-- paper:arxiv-2503-09215 --> | arXiv 2025 | — |
| [**ProphetDWM**: A Driving World Model for Rolling Out Future Actions and Videos](https://arxiv.org/abs/2505.18650) <!-- paper:arxiv-2505-18650 --> | arXiv 2025 | — |
| [Seeing Clearly, Forgetting Deeply: Revisiting Fine-Tuned Video Generators for Driving Simulation](https://arxiv.org/abs/2508.16512) <!-- paper:arxiv-2508-16512 --> | arXiv 2025 | — |
| [Simulating the Visual World with Artificial Intelligence: A Roadmap](https://arxiv.org/abs/2511.08585) <!-- paper:arxiv-2511-08585 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://world-model-roadmap.github.io/) |
| [**UniMLVG**: Unified Framework for Multi-view Long Video Generation with Comprehensive Control Capabilities for Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_UniMLVG_Unified_Framework_for_Multi-view_Long_Video_Generation_with_Comprehensive_ICCV_2025_paper.html) <!-- paper:arxiv-2412-04842 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/SenseTime-FVG/OpenDWM?style=flat-square&logo=github&label=Stars)](https://github.com/SenseTime-FVG/OpenDWM) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://sensetime-fvg.github.io/UniMLVG/) |
| [VaViM and VaVAM: Autonomous Driving through Video Generative Modeling](https://arxiv.org/abs/2502.15672) <!-- paper:arxiv-2502-15672 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/valeoai/VideoActionModel?style=flat-square&logo=github&label=Stars)](https://github.com/valeoai/VideoActionModel) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://valeoai.github.io/vavim-vavam/) |
| [**DINO-Foresight**: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) <!-- paper:arxiv-2412-11673 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://dino-foresight.github.io/) |
| [**DriveDreamer-2**: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) <!-- paper:drivedreamer-2 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivedreamer2.github.io/) |
| [**DriveDreamer**: Towards Real-world-driven World Models for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6416_ECCV_2024_paper.php) <!-- paper:drivedreamer --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/JeffWang987/DriveDreamer?style=flat-square&logo=github&label=Stars)](https://github.com/JeffWang987/DriveDreamer) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivedreamer.github.io/) |
| [**DrivingDiffusion**: Layout-Guided Multi-View Driving Scenarios Video Generation with Latent Diffusion Model](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10097_ECCV_2024_paper.php) <!-- paper:drivingdiffusion --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/shalfun/DrivingDiffusion?style=flat-square&logo=github&label=Stars)](https://github.com/shalfun/DrivingDiffusion) |
| [**DrivingWorld**: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) <!-- paper:arxiv-2412-19505 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/YvanYin/DrivingWorld?style=flat-square&logo=github&label=Stars)](https://github.com/YvanYin/DrivingWorld) |
| [**InfinityDrive**: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) <!-- paper:arxiv-2412-01522 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://metadrivescape.github.io/papers_project/InfinityDrive/page.html) |
| [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) <!-- paper:arxiv-2405-05956 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/sreeramsa/DriveSim?style=flat-square&logo=github&label=Stars)](https://github.com/sreeramsa/DriveSim) |
| [**GAIA-1**: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) <!-- paper:gaia-1 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wayve.ai/thinking/introducing-gaia1/) |
<!-- topic-world-model-video-generation:end -->

<!-- topic-world-model-latent-world-models:start -->

<a name="topic-world-model-latent-world-models"></a>

### Latent World Models

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**AffordDrive3D**: Affordance-Aware World-Action Modeling with Spatial Understanding](https://arxiv.org/abs/2610.11060) <!-- paper:arxiv-2610-11060 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://afforddrive3d.github.io/) |
| [**APLaW-V2X**: Asynchronous Persistent Latent Worlds for Cooperative Generative Planning](https://arxiv.org/abs/2611.35487) <!-- paper:arxiv-2611-35487 --> | arXiv 2026 | — |
| [**AR-WAM**: efficient streaming world-action modeling for autonomous driving](https://arxiv.org/abs/2611.21851) <!-- paper:arxiv-2611-21851 --> | arXiv 2026 | — |
| [**Auto-JEPA**: A Latent World Model of Continuous Intent for End-to-End Autonomous Driving](https://arxiv.org/abs/2607.29031) <!-- paper:arxiv-2607-29031 --> | arXiv 2026 | — |
| [**BrainWAM**: Action-Space Coordination of Semantic Priors and Predictive Dynamics for Autonomous Driving](https://arxiv.org/abs/2608.12854) <!-- paper:arxiv-2608-12854 --> | arXiv 2026 | — |
| [**CoWorld-VLA**: Thinking in a Multi-Expert World Model for Autonomous Driving](https://arxiv.org/abs/2605.10426) <!-- paper:arxiv-2605-10426 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/AFARI-Research/CoWorld-VLA?style=flat-square&logo=github&label=Stars)](https://github.com/AFARI-Research/CoWorld-VLA) |
| [**DA-WAM**: Decision-Aligned Future Latents for Driving World Models](https://arxiv.org/abs/2608.19085) <!-- paper:arxiv-2608-19085 --> | arXiv 2026 | — |
| [Diffusion Transformer World-Action Model for AV Scene Prediction](https://arxiv.org/abs/2606.12987) <!-- paper:arxiv-2606-12987 --> | arXiv 2026 | — |
| [**Dreamer-SAC**: Off-Policy Learning in Latent World Models for Sample-Efficient Autonomous Driving](https://arxiv.org/abs/2608.10386) <!-- paper:arxiv-2608-10386 --> | arXiv 2026 | — |
| [**Drive-HWM**: Hierarchical World Models for Dynamic-Latent Guided Autonomous Driving](https://arxiv.org/abs/2609.03572) <!-- paper:arxiv-2609-03572 --> | arXiv 2026 | — |
| [**DriveCache**: Action-Aware Caching for Driving World Model Inference](https://arxiv.org/abs/2608.16354) <!-- paper:arxiv-2608-16354 --> | arXiv 2026 | — |
| [**Driver-WM**: A Driver-Centric Traffic-Conditioned Latent World Model for In-Cabin Dynamics Rollout](https://eccv.ecva.net/virtual/2026/poster/3775) <!-- paper:arxiv-2605-05092 --> | ECCV 2026 | — |
| [**DriveUniTok**: A Unified Multimodal Tokenizer for Driving World-Action Models](https://arxiv.org/abs/2610.35044) <!-- paper:arxiv-2610-35044 --> | arXiv 2026 | — |
| [**DriveVLA-W0**: World Models Amplify Data Scaling Law in Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d70423f59c5fdd24f0dd3fa52e34623-Abstract-Conference.html) <!-- paper:arxiv-2510-12796 --> | ICLR 2026 | — |
| [**DriveWLA**: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving](https://arxiv.org/abs/2610.17903) <!-- paper:arxiv-2610-17903 --> | arXiv 2026 | — |
| [Geographic Diversity Beats Data Volume for Cross-Domain Generalization in Zero-Label JEPA Driving World Models](https://arxiv.org/abs/2607.04500) <!-- paper:arxiv-2607-04500 --> | arXiv 2026 | — |
| [**GeoWM**: Efficient Direct World Modeling in Explicit Geometry](https://arxiv.org/abs/2610.07381) <!-- paper:arxiv-2610-07381 --> | arXiv 2026 | — |
| [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) <!-- paper:arxiv-2608-11601 --> | arXiv 2026 | — |
| [**HyWorldVLA**: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving](https://arxiv.org/abs/2607.20988) <!-- paper:arxiv-2607-20988 --> | arXiv 2026 | — |
| [**LandV**: Multimodal World Modeling for Autonomous Driving via Modality-Aligned Asymmetric Dual-Stream Architecture](https://arxiv.org/abs/2611.38945) <!-- paper:arxiv-2611-38945 --> | arXiv 2026 | — |
| [Latent World Models for Automated Driving: A Unified Taxonomy, Evaluation Framework, and Open Challenges](https://arxiv.org/abs/2603.09086) <!-- paper:arxiv-2603-09086 --> | arXiv 2026 | — |
| [**LIDAR-AD**: A Decoder-Free Latent-Interaction Dreamer with Action-Residual Chains for Autonomous Driving](https://arxiv.org/abs/2607.11964) <!-- paper:arxiv-2607-11964 --> | arXiv 2026 | — |
| [M$^\\text{4}$World: A Multi-view Multimodal Driving World Model for Interactive Object Manipulation and Minute-long Streaming](https://arxiv.org/abs/2607.14005) <!-- paper:arxiv-2607-14005 --> | arXiv 2026 | — |
| [Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving](https://arxiv.org/abs/2611.22691) <!-- paper:arxiv-2611-22691 --> | arXiv 2026 | — |
| [**MM-Future**: Multi-Mode Joint World-Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) <!-- paper:arxiv-2609-20377 --> | arXiv 2026 | — |
| [**MomWorld**: Momentum-Aware Latent World Model for Long-Horizon Autonomous Driving](https://arxiv.org/abs/2609.33737) <!-- paper:arxiv-2609-33737 --> | arXiv 2026 | — |
| [**OmniPersist**: Persistent Dynamic World Modeling via Coupled Panoramic Evolution](https://arxiv.org/abs/2611.32473) <!-- paper:arxiv-2611-32473 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://omnipersist.github.io/) |
| [Orbis 2: A Hierarchical World Model for Driving](https://arxiv.org/abs/2607.15898) <!-- paper:arxiv-2607-15898 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lmb-freiburg.github.io/orbis2.github.io/) |
| [**RAYNOVA**: Scale-Temporal Autoregressive World Modeling in Ray Space](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_RAYNOVA_Scale-Temporal_Autoregressive_World_Modeling_in_Ray_Space_CVPR_2026_paper.html) <!-- paper:arxiv-2602-20685 --> | CVPR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://raynova-ai.github.io/) |
| [**ReactDrive**: Self-Reactive Driving World Model](https://arxiv.org/abs/2611.27024) <!-- paper:arxiv-2611-27024 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://reactdrive.github.io/) |
| [**ReDrive**: Shaping Representations with World Modeling for End-to-End Driving](https://arxiv.org/abs/2609.33854) <!-- paper:arxiv-2609-33854 --> | arXiv 2026 | — |
| [Rethinking Driving World Model as Synthetic Data Generator for Perception Tasks](https://proceedings.iclr.cc/paper_files/paper/2026/hash/db6caae0f83e45e454e2215f07e7c5af-Abstract-Conference.html) <!-- paper:arxiv-2510-19195 --> | ICLR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wm-research.github.io/Dream4Drive/) |
| [**SafeDriveVLA**: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) <!-- paper:arxiv-2610-20609 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/ASGuard-UCI/safedrive-vla?style=flat-square&logo=github&label=Stars)](https://github.com/ASGuard-UCI/safedrive-vla) |
| [Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles](https://arxiv.org/abs/2609.04364) <!-- paper:arxiv-2609-04364 --> | arXiv 2026 | — |
| [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) <!-- paper:arxiv-2606-01935 --> | arXiv 2026 | — |
| [**WALT**: Learning World-Model-Aligned Latent Trajectories for Autonomous Driving](https://arxiv.org/abs/2609.30436) <!-- paper:arxiv-2609-30436 --> | arXiv 2026 | — |
| [**World4Scorer**: Outcome-Grounded World Modeling for Autonomous Driving](https://arxiv.org/abs/2609.36438) <!-- paper:arxiv-2609-36438 --> | arXiv 2026 | — |
| [**WorldVLM**: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) <!-- paper:arxiv-2603-14497 --> | arXiv 2026 | — |
| [**X-Mind**: Efficient Visual Chain-of-Thought via Predictive World Model for End-to-End Driving](https://arxiv.org/abs/2606.28758) <!-- paper:arxiv-2606-28758 --> | arXiv 2026 | — |
| [**DualTopo**: Spatio-Temporal Lane Graph Generation with Dual Latent World Models and Parallel Query Supervision](https://arxiv.org/abs/2507.23325) <!-- paper:arxiv-2507-23325 --> | arXiv 2025 | — |
| [Enhancing End-to-End Autonomous Driving with Latent World Model](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6aa4967920e495e90aeeaa3acf18d019-Abstract-Conference.html) <!-- paper:arxiv-2406-08481 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/BraveGroup/LAW?style=flat-square&logo=github&label=Stars)](https://github.com/BraveGroup/LAW) |
| [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Epona_Autoregressive_Diffusion_World_Model_for_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:arxiv-2506-24113 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/Kevin-thu/Epona?style=flat-square&logo=github&label=Stars)](https://github.com/Kevin-thu/Epona) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://kevin-thu.github.io/Epona/) |
| [Generating Multimodal Driving Scenes via Next-Scene Prediction](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Generating_Multimodal_Driving_Scenes_via_Next-Scene_Prediction_CVPR_2025_paper.html) <!-- paper:arxiv-2503-14945 --> | CVPR 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yanhaowu.github.io/UMGen/) |
| [**InDRiVE**: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement](https://arxiv.org/abs/2512.18850) <!-- paper:arxiv-2512-18850 --> | arXiv 2025 | — |
| [**LongDWM**: Cross-Granularity Distillation for Building a Long-Term Driving World Model](https://arxiv.org/abs/2506.01546) <!-- paper:arxiv-2506-01546 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://Wang-Xiaodong1899.github.io/longdwm/) |
| [**MUVO**: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://doi.org/10.1109/IV64158.2025.11097718) <!-- paper:arxiv-2311-11762 --> | IEEE IV 2025 | — |
| [Think Before You Drive: World Model-Inspired Multimodal Grounding for Autonomous Vehicles](https://arxiv.org/abs/2512.03454) <!-- paper:arxiv-2512-03454 --> | arXiv 2025 | — |
| [Unlocking Efficient Vehicle Dynamics Modeling via Analytic World Models](https://arxiv.org/abs/2502.10012) <!-- paper:arxiv-2502-10012 --> | arXiv 2025 | — |
| [World Model-Based End-to-End Scene Generation for Accident Anticipation in Autonomous Driving](https://arxiv.org/abs/2507.12762) <!-- paper:arxiv-2507-12762 --> | arXiv 2025 | — |
| [**CarDreamer**: Open-Source Learning Platform for World Model based Autonomous Driving](https://arxiv.org/abs/2405.09111) <!-- paper:arxiv-2405-09111 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/ucd-dare/CarDreamer?style=flat-square&logo=github&label=Stars)](https://github.com/ucd-dare/CarDreamer) |
| [**Copilot4D**: Learning Unsupervised World Models for Autonomous Driving via Discrete Diffusion](https://proceedings.iclr.cc/paper_files/paper/2024/hash/1d41343cf93afd6456db3d1820ce1a58-Abstract-Conference.html) <!-- paper:copilot4d --> | ICLR 2024 | — |
| [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) <!-- paper:arxiv-2412-09627 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/wzzheng/Doe?style=flat-square&logo=github&label=Stars)](https://github.com/wzzheng/Doe) |
| [From Imitation to Exploration: End-to-end Autonomous Driving based on World Model](https://arxiv.org/abs/2410.02253) <!-- paper:arxiv-2410-02253 --> | arXiv 2024 | — |
| [**GenAD**: Generalized Predictive Model for Autonomous Driving](https://arxiv.org/abs/2403.09630) <!-- paper:arxiv-2403-09630 --> | arXiv 2024 | — |
| [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) <!-- paper:arxiv-2409-15730 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/Sephirex-X/LatentDriver?style=flat-square&logo=github&label=Stars)](https://github.com/Sephirex-X/LatentDriver) |
| [Mitigating Covariate Shift in Imitation Learning for Autonomous Vehicles Using Latent Space Generative World Models](https://arxiv.org/abs/2409.16663) <!-- paper:arxiv-2409-16663 --> | arXiv 2024 | — |
| [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) <!-- paper:arxiv-2412-08410 --> | arXiv 2024 | — |
| [**ADriver-I**: A General World Model for Autonomous Driving](https://arxiv.org/abs/2311.13549) <!-- paper:arxiv-2311-13549 --> | arXiv 2023 | — |
| [Categorical Traffic Transformer: Interpretable and Diverse Behavior Prediction with Tokenized Latent](https://arxiv.org/abs/2311.18307) <!-- paper:arxiv-2311-18307 --> | arXiv 2023 | — |
| [**TrafficBots**: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://doi.org/10.1109/ICRA48891.2023.10161243) <!-- paper:trafficbots --> | ICRA 2023 | [![GitHub stars](https://img.shields.io/github/stars/zhejz/TrafficBots?style=flat-square&logo=github&label=Stars)](https://github.com/zhejz/TrafficBots) |
<!-- topic-world-model-latent-world-models:end -->

<!-- topic-world-model-scene-prediction-and-generation:start -->

<a name="topic-world-model-scene-prediction-and-generation"></a>

### Other Scene Prediction and Generation Methods

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Apollo World: Building Driveable Worlds at Scale](https://arxiv.org/abs/2611.36445) <!-- paper:arxiv-2611-36445 --> | arXiv 2026 | — |
| [Bridging Scene Generation and Planning: Driving with World Model via Unifying Vision and Motion Representation](https://arxiv.org/abs/2603.14948) <!-- paper:arxiv-2603-14948 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/TabGuigui/WorldDrive?style=flat-square&logo=github&label=Stars)](https://github.com/TabGuigui/WorldDrive) |
| [**CaFe**: Causally Faithful Conditional Traffic Scenario Generation](https://arxiv.org/abs/2611.22855) <!-- paper:arxiv-2611-22855 --> | arXiv 2026 | — |
| [**CrashDojo**: Accident-Grounded World Models as Closed-Loop Safety Examiners for Autonomous Driving Planners](https://arxiv.org/abs/2611.35682) <!-- paper:arxiv-2611-35682 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/HaoyunT/CrashDojo?style=flat-square&logo=github&label=Stars)](https://github.com/HaoyunT/CrashDojo) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://crashdojo.github.io/) |
| [**CRISP**: A Spatiotemporal Camera-Radar Backbone for Driving via Forecasting-Based World-Model Pretraining](https://arxiv.org/abs/2607.04541) <!-- paper:arxiv-2607-04541 --> | arXiv 2026 | — |
| [**Discrete-WAM**: Unified Discrete Vision-Action Token Editing for World-Policy Learning](https://arxiv.org/abs/2606.05645) <!-- paper:arxiv-2606-05645 --> | arXiv 2026 | — |
| [Driving World Models Move the Camera, Not the Scene](https://arxiv.org/abs/2611.15260) <!-- paper:arxiv-2611-15260 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://joefeng0571.github.io/retime-compose/) |
| [Efficient World-Model Planning via Physics-Guided Search Distillation](https://arxiv.org/abs/2611.24171) <!-- paper:arxiv-2611-24171 --> | arXiv 2026 | — |
| [**GEM**: Generating LiDAR World Model via Deformable Mamba](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_GEM_Generating_LiDAR_World_Model_via_Deformable_Mamba_CVPR_2026_paper.html) <!-- paper:arxiv-2605-07326 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/wuyang98/GEM?style=flat-square&logo=github&label=Stars)](https://github.com/wuyang98/GEM) |
| [**GuidedWAM**: Training-Free Energy Guidance for World Action Models in Autonomous Driving](https://arxiv.org/abs/2611.07912) <!-- paper:arxiv-2611-07912 --> | arXiv 2026 | — |
| [**HEAT**: Heterogeneous End-to-End Autonomous Driving via Trajectory-Guided World Models](https://arxiv.org/abs/2605.19631) <!-- paper:arxiv-2605-19631 --> | arXiv 2026 | — |
| [**HelloWorld**: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) <!-- paper:arxiv-2609-28931 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://helloworld-4d.github.io) |
| [Imagine Smarter, Drive Faster: Efficient World Modeling for Decision-Aware Autonomous Driving](https://arxiv.org/abs/2611.28779) <!-- paper:arxiv-2611-28779 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/MoyangSensei/FastWorld?style=flat-square&logo=github&label=Stars)](https://github.com/MoyangSensei/FastWorld) |
| [**LaGen**: Towards Autoregressive LiDAR Scene Generation](https://eccv.ecva.net/virtual/2026/poster/4888) <!-- paper:arxiv-2511-21256 --> | ECCV 2026 | [![GitHub stars](https://img.shields.io/github/stars/szzhou88/LaGen?style=flat-square&logo=github&label=Stars)](https://github.com/szzhou88/LaGen) |
| [Learning to Interact in Multi-Agent Self-Play for Controllable Autonomous Driving Scenario Generation](https://arxiv.org/abs/2611.24876) <!-- paper:arxiv-2611-24876 --> | arXiv 2026 | — |
| [Long-Horizon Consistent and Interaction-Aware World Models for Multi-Style End-to-End Driving](https://arxiv.org/abs/2609.03225) <!-- paper:arxiv-2609-03225 --> | arXiv 2026 | — |
| [Long-term Traffic Simulation via Structured Autoregressive Modeling](https://eccv.ecva.net/virtual/2026/poster/5085) <!-- paper:arxiv-2606-31209 --> | ECCV 2026 | — |
| [**MORE**: Learning Motion-Oriented Registers for Driving World Models and Planning](https://arxiv.org/abs/2610.14871) <!-- paper:arxiv-2610-14871 --> | arXiv 2026 | — |
| [Multi-Agent Embodied Autonomous Driving (MAEAD): From V2X Information Exchange to Shared World Models](https://arxiv.org/abs/2606.13840) <!-- paper:arxiv-2606-13840 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/dl-m9/Multi-Agent-Embodied-Autonomous-Driving?style=flat-square&logo=github&label=Stars)](https://github.com/dl-m9/Multi-Agent-Embodied-Autonomous-Driving) |
| [NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation](https://arxiv.org/abs/2606.03159) <!-- paper:arxiv-2606-03159 --> | arXiv 2026 | — |
| [**PhysWAM**: Physically Consistent World Action Model for Autonomous Driving](https://arxiv.org/abs/2609.37970) <!-- paper:arxiv-2609-37970 --> | arXiv 2026 | — |
| [**ReWAM**: Reciprocal World Action Models for Interactive Autonomous Driving](https://arxiv.org/abs/2609.39245) <!-- paper:arxiv-2609-39245 --> | arXiv 2026 | — |
| [Risk-Aware World Model Predictive Control for Generalizable End-to-End Autonomous Driving](https://arxiv.org/abs/2602.23259) <!-- paper:arxiv-2602-23259 --> | arXiv 2026 | — |
| [See Tomorrow, Act Today: Foresight-Driven Autonomous Driving](https://arxiv.org/abs/2605.07195) <!-- paper:arxiv-2605-07195 --> | arXiv 2026 | — |
| [Self-Aware Active Learning Enables Continual Improvement in Autonomous Driving](https://arxiv.org/abs/2608.29772) <!-- paper:arxiv-2608-29772 --> | arXiv 2026 | — |
| [**SilentWAM**: Planning in the Masked State of a Diffusion World Model](https://arxiv.org/abs/2611.29125) <!-- paper:arxiv-2611-29125 --> | arXiv 2026 | — |
| [Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving](https://arxiv.org/abs/2611.05072) <!-- paper:arxiv-2611-05072 --> | arXiv 2026 | — |
| [Vega: Learning to Drive with Natural Language Instructions](https://arxiv.org/abs/2603.25741) <!-- paper:arxiv-2603-25741 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/zuosc19/Vega?style=flat-square&logo=github&label=Stars)](https://github.com/zuosc19/Vega) |
| [**WAM-Sim0.1**: World Anchored Memory Meets Online RL for Consistent and Realistic Driving Simulation](https://arxiv.org/abs/2611.07939) <!-- paper:arxiv-2611-07939 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://fudan-generative-vision.github.io/WAM-Sim) |
| [World Action Critic (WAC) Model: Joint Foresight and Criticism for Policy Learning](https://arxiv.org/abs/2610.22825) <!-- paper:arxiv-2610-22825 --> | arXiv 2026 | — |
| [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://arxiv.org/abs/2607.10630) <!-- paper:arxiv-2607-10630 --> | arXiv 2026 | — |
| [**Cosmos-Drive-Dreams**: Scalable Synthetic Driving Data Generation with World Foundation Models](https://arxiv.org/abs/2506.09042) <!-- paper:arxiv-2506-09042 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.nvidia.com/labs/toronto-ai/cosmos_drive_dreams/) |
| [Dream to Drive with Predictive Individual World Model](https://doi.org/10.1109/TIV.2024.3408830) <!-- paper:arxiv-2501-16733 --> | IEEE T-IV 2025 | [![GitHub stars](https://img.shields.io/github/stars/gaoyinfeng/PIWM?style=flat-square&logo=github&label=Stars)](https://github.com/gaoyinfeng/PIWM) |
| [**DriVerse**: Navigation World Model for Driving Simulation via Multimodal Trajectory Prompting and Motion Alignment](https://arxiv.org/abs/2504.18576) <!-- paper:arxiv-2504-18576 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/shalfun/DriVerse?style=flat-square&logo=github&label=Stars)](https://github.com/shalfun/DriVerse) |
| [From Forecasting to Planning: Policy World Model for Collaborative State-Action Prediction](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c3b3c5f9297ad0012cfe7188c34cea0e-Abstract-Conference.html) <!-- paper:arxiv-2510-19654 --> | NeurIPS 2025 | [![GitHub stars](https://img.shields.io/github/stars/6550Zhao/Policy-World-Model?style=flat-square&logo=github&label=Stars)](https://github.com/6550Zhao/Policy-World-Model) |
| [**GAIA-2**: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) <!-- paper:gaia-2 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wayve.ai/thinking/gaia-2/) |
| [**GEM**: A Generalizable Ego-Vision Multimodal World Model for Fine-Grained Ego-Motion, Object Dynamics, and Scene Composition Control](https://openaccess.thecvf.com/content/CVPR2025/html/Hassan_GEM_A_Generalizable_Ego-Vision_Multimodal_World_Model_for_Fine-Grained_Ego-Motion_CVPR_2025_paper.html) <!-- paper:arxiv-2412-11198 --> | CVPR 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://vita-epfl.github.io/GEM.github.io/) |
| [**ImagiDrive**: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) <!-- paper:arxiv-2508-11428 --> | arXiv 2025 | — |
| [**MindDrive**: An All-in-One Framework Bridging World Models and Vision-Language Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2512.04441) <!-- paper:arxiv-2512-04441 --> | arXiv 2025 | — |
| [**ReSim**: Reliable World Simulation for Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f502981cbe221d857ad409450a7917c3-Abstract-Conference.html) <!-- paper:arxiv-2506-09981 --> | NeurIPS 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://opendrivelab.com/ReSim) |
| [**STAGE**: A Stream-Centric Generative World Model for Long-Horizon Driving-Scene Simulation](https://arxiv.org/abs/2506.13138) <!-- paper:arxiv-2506-13138 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://4dvlab.github.io/STAGE/) |
| [Generating Out-Of-Distribution Scenarios Using Language Models](https://arxiv.org/abs/2411.16554) <!-- paper:arxiv-2411-16554 --> | arXiv 2024 | — |
| [**Imagine-2-Drive**: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) <!-- paper:arxiv-2411-10171 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://anantagrg.github.io/Imagine-2-Drive.github.io/) |
| [**SceneDiffuser**: Efficient and Controllable Driving Simulation Initialization and Rollout](https://proceedings.neurips.cc/paper_files/paper/2024/hash/64ff8d0bf0b0fe2b872a42a0de9668f8-Abstract-Conference.html) <!-- paper:arxiv-2412-12129 --> | NeurIPS 2024 | — |
| [Language-Guided Traffic Simulation via Scene-Level Diffusion](https://arxiv.org/abs/2306.06344) <!-- paper:arxiv-2306-06344 --> | arXiv 2023 | — |
| [Symphony: Learning Realistic and Diverse Agents for Autonomous Driving Simulation](https://arxiv.org/abs/2205.03195) <!-- paper:arxiv-2205-03195 --> | arXiv 2022 | — |
<!-- topic-world-model-scene-prediction-and-generation:end -->

<!-- category-world-model:end -->

<!-- category-planning-control:start -->

<!-- intro-planning-control:start -->

<a name="category-planning-control"></a>

## 🎯 Planning, Decision-Making and Control · 28

Motion planning, decision and control policies, reinforcement learning, MPC and safety-constrained control.

<!-- intro-planning-control:end -->

<!-- topic-planning-control-safety-and-reachability:start -->

<a name="topic-planning-control-safety-and-reachability"></a>

### Safety, Reachability and Risk

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Integrated safety-critical motion planning and control strategy for emergency lane changes of autonomous vehicles](https://www.sciencedirect.com/science/article/abs/pii/S0967066126005083) <!-- paper:doi-10-1016-j-conengprac-2026-107265 --> | Control Engineering Practice 2027 | — |
| [Safe motion planner for autonomous driving based on LPV MPC and reachability analysis](https://doi.org/10.1016/j.conengprac.2024.105932) <!-- paper:doi-10-1016-j-conengprac-2024-105932 --> | Control Engineering Practice 2024 | — |
| [Probabilistic Traversability Model for Risk-Aware Motion Planning in Off-Road Environments](https://doi.org/10.1109/iros55552.2023.10341350) <!-- paper:doi-10-1109-iros55552-2023-10341350 --> | IROS 2023 | — |
| [Real-Time Capable Decision Making for Autonomous Driving Using Reachable Sets](https://arxiv.org/abs/2309.12289) <!-- paper:arxiv-2309-12289 --> | arXiv 2023 | — |
<!-- topic-planning-control-safety-and-reachability:end -->

<!-- topic-planning-control-mpc-and-motion-control:start -->

<a name="topic-planning-control-mpc-and-motion-control"></a>

### Model Predictive Control and Motion Control

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving](https://doi.org/10.48550/arXiv.2610.18167) <!-- paper:arxiv-2610-18167 --> | arXiv 2026 | — |
| [Coordinated Steering and Driving Actuation for Autonomous Vehicle Drifting Using Physics-Guided SCvx NMPC](https://doi.org/10.3390/act15090456) <!-- paper:doi-10-3390-act15090456 --> | Actuators 2026 | — |
| [MPC-Guided Policy Learning for Real-Time Integrated Longitudinal–Lateral–Vertical Vehicle Motion Control](https://doi.org/10.1109/tmech.2026.3735941) <!-- paper:doi-10-1109-tmech-2026-3735941 --> | IEEE/ASME T-Mech 2026 | — |
| [Friction-adaptive stochastic nonlinear model predictive control for autonomous vehicles](https://doi.org/10.1080/00423114.2023.2219791) <!-- paper:doi-10-1080-00423114-2023-2219791 --> | Vehicle System Dynamics 2024 | — |
| [Trajectory Planning and Control of Autonomous Vehicle Under Extreme Conditions Based on Autonomous Drift](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154033079254508380)<br>基于自主漂移的自动驾驶车辆极限工况轨迹规划与控制 <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-10-006 --> | 汽车工程 2024 | — |
| [Adaptive Control Strategy for Vehicle Yaw Stability Considering Dynamic Multi-objective Requirements](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154021707040936701)<br>考虑动态多目标需求的车辆横摆稳定性自适应控制策略 <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-12-018 --> | 汽车工程 2024 | — |
<!-- topic-planning-control-mpc-and-motion-control:end -->

<!-- topic-planning-control-driving-planners-and-policies:start -->

<a name="topic-planning-control-driving-planners-and-policies"></a>

### Planning, Trajectories and Driving Policies

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**AXE**: AlpaSim E2E Closed Loop Challenge Technical Report](https://arxiv.org/abs/2611.30511) <!-- paper:arxiv-2611-30511 --> | arXiv 2026 | — |
| [**ForeseeDrive**: Future-Token Conditioning for Anticipatory Generative Driving](https://arxiv.org/abs/2611.14286) <!-- paper:arxiv-2611-14286 --> | arXiv 2026 | — |
| [From Proxy Learning to Driving Decisions: A Transfer-Based Framework for Evaluating Future-Aware Autonomous Driving Planners](https://arxiv.org/abs/2609.02688) <!-- paper:arxiv-2609-02688 --> | arXiv 2026 | — |
| [**OSWAM**: An Effective World Action Model with One-Step Action Generation](https://arxiv.org/abs/2610.35850) <!-- paper:arxiv-2610-35850 --> | arXiv 2026 | — |
| [**TrajWAM**: Trajectory-Conditioned Future Learning for Vision-Language Driving](https://arxiv.org/abs/2611.24192) <!-- paper:arxiv-2611-24192 --> | arXiv 2026 | — |
| [**WAM-Flow**: Parallel Coarse-to-Fine Motion Planning via Discrete Flow Matching for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_WAM-Flow_Parallel_Coarse-to-Fine_Motion_Planning_via_Discrete_Flow_Matching_for_CVPR_2026_paper.html) <!-- paper:arxiv-2512-06112 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/fudan-generative-vision/WAM-Flow?style=flat-square&logo=github&label=Stars)](https://github.com/fudan-generative-vision/WAM-Flow) |
| [Flow Matching-Based Autonomous Driving Planning with Advanced Interactive Behavior Modeling](https://papers.neurips.cc/paper_files/paper/2025/hash/36d1e8aa9ceec3b781682bf5e63c31bf-Abstract-Conference.html) <!-- paper:arxiv-2510-11083 --> | NeurIPS 2025 | [![GitHub stars](https://img.shields.io/github/stars/DiffusionAD/Flow-Planner?style=flat-square&logo=github&label=Stars)](https://github.com/DiffusionAD/Flow-Planner) |
| [Intelligent Vehicle Driving Decisions and Longitudinal–Lateral Trajectory Planning Considering Road Surface State Mutation](https://www.mdpi.com/2076-0825/14/9/431) <!-- paper:doi-10-3390-act14090431 --> | Actuators 2025 | — |
| [Predictive Ecological Cooperative Control of Electric Vehicles Platoon on Hilly Roads](https://doi.org/10.1186/s10033-025-01187-w) <!-- paper:doi-10-1186-s10033-025-01187-w --> | Chinese Journal of Mechanical Engineering 2025 | — |
| [Dual-layer Path Planning for Intelligent Vehicles Informing Tire-road Friction Limits](https://zgglxb.chd.edu.cn/CN/lexeme/showArticleByLexeme.do?articleID=5206)<br>考虑胎路附着极限的智能汽车双层路径规划 <!-- paper:doi-10-19721-j-cnki-1001-7372-2025-10-030 --> | 中国公路学报 2025 | — |
| [Adaptive Planning and Control with Time-Varying Tire Models for Autonomous Racing Using Extreme Learning Machine](https://doi.org/10.1109/icra57147.2024.10610848) <!-- paper:doi-10-1109-icra57147-2024-10610848 --> | ICRA 2024 | — |
| [**PlanAgent**: A Multi-modal Large Language Agent for Closed-loop Vehicle Motion Planning](https://arxiv.org/abs/2406.01587) <!-- paper:arxiv-2406-01587 --> | arXiv 2024 | — |
| [Safe and Efficient Trajectory Planning Considering Longitudinal and Lateral Coupled Limits](https://doi.org/10.1109/tvt.2024.3367125) <!-- paper:doi-10-1109-tvt-2024-3367125 --> | IEEE TVT 2024 | — |
| [Solving Motion Planning Tasks with a Scalable Generative Model](https://arxiv.org/abs/2407.02797) <!-- paper:arxiv-2407-02797 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/HorizonRobotics/GUMP?style=flat-square&logo=github&label=Stars)](https://github.com/HorizonRobotics/GUMP) |
| [**SubjectDrive**: Scaling Generative Data in Autonomous Driving via Subject Control](https://arxiv.org/abs/2403.19438) <!-- paper:arxiv-2403-19438 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://subjectdrive.github.io/) |
| [**BEVGPT**: Generative Pre-trained Large Model for Autonomous Driving Prediction, Decision-Making, and Planning](https://arxiv.org/abs/2310.10357) <!-- paper:arxiv-2310-10357 --> | arXiv 2023 | — |
| [Learning Policies for Automated Racing Using Vehicle Model Gradients](https://doi.org/10.1109/ojits.2023.3237977) <!-- paper:doi-10-1109-ojits-2023-3237977 --> | IEEE OJ-ITS 2023 | — |
| [Hierarchical Model-Based Imitation Learning for Planning in Autonomous Driving](https://arxiv.org/abs/2210.09539) <!-- paper:arxiv-2210-09539 --> | arXiv 2022 | — |
<!-- topic-planning-control-driving-planners-and-policies:end -->

<!-- category-planning-control:end -->

<!-- category-adaptation:start -->

<!-- intro-adaptation:start -->

<a name="category-adaptation"></a>

## 🔄 Closed-Loop Learning and Adaptation · 6

Online and continual learning, cross-vehicle generalization, sim-to-real transfer and data-centric improvement.

<!-- intro-adaptation:end -->

<!-- topic-adaptation-transfer-and-data:start -->

<a name="topic-adaptation-transfer-and-data"></a>

### Sim-to-Real, Transfer and Data-Centric Learning

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**DriveCtrl**: Conditioned Sim-to-Real Driving Video Generation](https://arxiv.org/abs/2605.15116) <!-- paper:arxiv-2605-15116 --> | arXiv 2026 | — |
| [AnyCar to Anywhere: Learning Universal Dynamics Model for Agile and Adaptive Mobility](https://doi.org/10.1109/icra55743.2025.11128396) <!-- paper:arxiv-2409-15783 --> | ICRA 2025 | [![GitHub stars](https://img.shields.io/github/stars/LeCAR-Lab/anycar?style=flat-square&logo=github&label=Stars)](https://github.com/LeCAR-Lab/anycar) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lecar-lab.github.io/anycar/) |
| [**AIDE**: An Automatic Data Engine for Object Detection in Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Liang_AIDE_An_Automatic_Data_Engine_for_Object_Detection_in_Autonomous_CVPR_2024_paper.html) <!-- paper:doi-10-1109-cvpr52733-2024-01392 --> | CVPR 2024 | — |
<!-- topic-adaptation-transfer-and-data:end -->

<!-- topic-adaptation-online-and-continual:start -->

<a name="topic-adaptation-online-and-continual"></a>

### Online and Continual Learning

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [Human-Guided Continual Learning for Personalized Decision-Making of Autonomous Driving](https://doi.org/10.1109/tits.2024.3524609) <!-- paper:doi-10-1109-tits-2024-3524609 --> | IEEE T-ITS 2025 | — |
| [**AgentsCoDriver**: Large Language Model Empowered Collaborative Driving with Lifelong Learning](https://arxiv.org/abs/2404.06345) <!-- paper:arxiv-2404-06345 --> | arXiv 2024 | — |
| [Continuously Learning, Adapting, and Improving: A Dual-Process Approach to Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html) <!-- paper:leapad --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/PJLab-ADG/LeapAD?style=flat-square&logo=github&label=Stars)](https://github.com/PJLab-ADG/LeapAD) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/LeapAD/) |
<!-- topic-adaptation-online-and-continual:end -->

<!-- category-adaptation:end -->

<!-- category-datasets-simulation:start -->

<!-- intro-datasets-simulation:start -->

<a name="category-datasets-simulation"></a>

## 📊 Datasets, Simulation and Benchmarks · 54

Datasets, simulators, evaluation protocols and benchmarks for safety, physical consistency and closed-loop driving.

<!-- intro-datasets-simulation:end -->

<!-- topic-datasets-simulation-simulators-and-scenarios:start -->

<a name="topic-datasets-simulation-simulators-and-scenarios"></a>

### Simulators and Scenario Generation

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**WorldOcc**: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors](https://arxiv.org/abs/2611.36881) <!-- paper:arxiv-2611-36881 --> | arXiv 2026 | — |
| [**DriveArena**: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_DriveArena_A_Closed-loop_Generative_Simulation_Platform_for_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:arxiv-2408-00415 --> | ICCV 2025 | — |
| [Promptable Closed-loop Traffic Simulation](https://proceedings.mlr.press/v270/tan25a.html) <!-- paper:arxiv-2409-05863 --> | CoRL 2025 | [![GitHub stars](https://img.shields.io/github/stars/Ariostgx/ProSim?style=flat-square&logo=github&label=Stars)](https://github.com/Ariostgx/ProSim) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://ariostgx.github.io/ProSim/) |
| [**SimWorld**: A Unified Benchmark for Simulator-Conditioned Scene Generation via World Model](https://arxiv.org/abs/2503.13952) <!-- paper:arxiv-2503-13952 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/Li-Zn-H/SimWorld?style=flat-square&logo=github&label=Stars)](https://github.com/Li-Zn-H/SimWorld) |
| [**Sto-CAV**: A Distributed Simulation Platform for Connected and Automated Vehicles Running With Heterogeneous Technologies and Devices in the Loop](https://doi.org/10.1109/access.2025.3572358) <!-- paper:doi-10-1109-access-2025-3572358 --> | IEEE Access 2025 | — |
| [**AD-VILS**: Implementation and Reliability Validation of Vehicle-in-the-Loop Simulation Platform for Evaluating Autonomous Driving Systems](https://doi.org/10.1109/access.2024.3492162) <!-- paper:doi-10-1109-access-2024-3492162 --> | IEEE Access 2024 | — |
| [**OASim**: an Open and Adaptive Simulator based on Neural Rendering for Autonomous Driving](https://arxiv.org/abs/2402.03830) <!-- paper:arxiv-2402-03830 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/PJLab-ADG/OASim?style=flat-square&logo=github&label=Stars)](https://github.com/PJLab-ADG/OASim) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/OASim/) |
| [**SimGen**: Simulator-conditioned Driving Scene Generation](https://proceedings.neurips.cc/paper_files/paper/2024/hash/57c5a7c83b056d74bc97b7db36bd3649-Abstract-Conference.html) <!-- paper:arxiv-2406-09386 --> | NeurIPS 2024 | — |
| [Testing Urban Interaction Scenarios Between Automated Vehicles and Vulnerable Road Users Using a Vehicle-in-The-Loop Test Bench and a Motion Laboratory](https://link.springer.com/chapter/10.1007/978-3-031-70392-8_112) <!-- paper:doi-10-1007-978-3-031-70392-8-112 --> | AVEC 2024 | — |
| [**MetaDrive**: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning](https://doi.org/10.1109/tpami.2022.3190471) <!-- paper:arxiv-2109-12674 --> | IEEE TPAMI 2023 | [![GitHub stars](https://img.shields.io/github/stars/metadriverse/metadrive?style=flat-square&logo=github&label=Stars)](https://github.com/metadriverse/metadrive) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://metadrive-simulator.readthedocs.io/) |
| [**UniSim**: A Neural Closed-Loop Sensor Simulator](https://openaccess.thecvf.com/content/CVPR2023/html/Yang_UniSim_A_Neural_Closed-Loop_Sensor_Simulator_CVPR_2023_paper.html) <!-- paper:arxiv-2308-01898 --> | CVPR 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://waabi.ai/research/unisim/) |
| [Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1838feeb71c4b4ea524d0df2f7074245-Abstract-Datasets_and_Benchmarks.html) <!-- paper:arxiv-2310-08710 --> | NeurIPS 2023 | [![GitHub stars](https://img.shields.io/github/stars/waymo-research/waymax?style=flat-square&logo=github&label=Stars)](https://github.com/waymo-research/waymax) |
| [An Environment for Autonomous Driving Decision-Making](https://github.com/Farama-Foundation/HighwayEnv) <!-- paper:highwayenv --> | HighwayEnv 2018 | [![GitHub stars](https://img.shields.io/github/stars/Farama-Foundation/HighwayEnv?style=flat-square&logo=github&label=Stars)](https://github.com/Farama-Foundation/HighwayEnv) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://highway-env.farama.org/) |
| [Microscopic Traffic Simulation using SUMO](https://doi.org/10.1109/itsc.2018.8569938) <!-- paper:doi-10-1109-itsc-2018-8569938 --> | ITSC 2018 | [![GitHub stars](https://img.shields.io/github/stars/eclipse-sumo/sumo?style=flat-square&logo=github&label=Stars)](https://github.com/eclipse-sumo/sumo) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://eclipse.dev/sumo/) |
| [**CARLA**: An Open Urban Driving Simulator](https://proceedings.mlr.press/v78/dosovitskiy17a.html) <!-- paper:arxiv-1711-03938 --> | CoRL 2017 | [![GitHub stars](https://img.shields.io/github/stars/carla-simulator/carla?style=flat-square&logo=github&label=Stars)](https://github.com/carla-simulator/carla) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://carla.org/) |
<!-- topic-datasets-simulation-simulators-and-scenarios:end -->

<!-- topic-datasets-simulation-closed-loop-and-safety:start -->

<a name="topic-datasets-simulation-closed-loop-and-safety"></a>

### Closed-Loop Evaluation and Safety

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**RAMACoBench**: A Real-Time Asynchronous Closed-Loop Benchmark for Autonomous Driving under Realistic Temporal Constraints](https://arxiv.org/abs/2612.10347) <!-- paper:arxiv-2612-10347 --> | arXiv 2026 | — |
| [Can combined virtual-real testing speed up autonomous vehicle testing? Findings from AEB field experiments](https://doi.org/10.1016/j.commtr.2025.100216) <!-- paper:doi-10-1016-j-commtr-2025-100216 --> | Communications in Transportation Research 2025 | — |
| [**Bench2Drive**: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) <!-- paper:arxiv-2406-03877 --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/Thinklab-SJTU/Bench2Drive?style=flat-square&logo=github&label=Stars)](https://github.com/Thinklab-SJTU/Bench2Drive) |
| [Comparison of Waymo rider-only crash data to human benchmarks at 7.1 million miles](https://doi.org/10.1080/15389588.2024.2380786) <!-- paper:arxiv-2312-12675 --> | Traffic Injury Prevention 2024 | — |
| [**NAVSIM**: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32768f7faf1995026ef9821c696f3404-Abstract-Datasets_and_Benchmarks_Track.html) <!-- paper:arxiv-2406-15349 --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/autonomousvision/navsim?style=flat-square&logo=github&label=Stars)](https://github.com/autonomousvision/navsim) |
| [Towards learning-based planning: The nuPlan benchmark for real-world autonomous driving](https://doi.org/10.1109/icra57147.2024.10610077) <!-- paper:arxiv-2403-04133 --> | ICRA 2024 | [![GitHub stars](https://img.shields.io/github/stars/motional/nuplan-devkit?style=flat-square&logo=github&label=Stars)](https://github.com/motional/nuplan-devkit) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://www.nuscenes.org/nuplan) |
| [Construction and Rethinking on Public Service Platform for Autonomous Driving Test](https://transport.chd.edu.cn/article/doi/10.19818/j.cnki.1671-1637.2023.06.001)<br>自动驾驶测试公共服务平台建设与思考 <!-- paper:doi-10-19818-j-cnki-1671-1637-2023-06-001 --> | 交通运输工程学报 2023 | — |
<!-- topic-datasets-simulation-closed-loop-and-safety:end -->

<!-- topic-datasets-simulation-datasets-and-perception:start -->

<a name="topic-datasets-simulation-datasets-and-perception"></a>

### Datasets and Perception Benchmarks

| Title | Pub. & Date | Code / Project |
| :--- | :--- | :--- |
| [**CaRS**: A Causal Intervention Segmentation Framework and Benchmark Dataset for Autonomous Driving under Transitional Weather Conditions](https://openaccess.thecvf.com/content/WACV2026/html/Madhavi_CaRS_A_Causal_Intervention_Segmentation_Framework_and_Benchmark_Dataset_for_WACV_2026_paper.html) <!-- paper:paper-dd07408959ed --> | WACV 2026 | — |
| [**DrivingGen**: A Comprehensive Benchmark for Generative Video World Models in Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a940e52cc37f63cd067c52265d1701cd-Abstract-Conference.html) <!-- paper:arxiv-2601-01528 --> | ICLR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivinggen-bench.github.io/) |
| [**GWMDriveVLA**: A Comprehensive Benchmark for Driving Vision-Language-Action Models](https://arxiv.org/abs/2611.40897) <!-- paper:arxiv-2611-40897 --> | arXiv 2026 | — |
| [**PanoBench**: A Panoptic Occupancy Prediction Benchmark for Autonomous Driving](https://arxiv.org/abs/2610.23537) <!-- paper:arxiv-2610-23537 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/fengyi233/PanoBench?style=flat-square&logo=github&label=Stars)](https://github.com/fengyi233/PanoBench) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://mias.group/PanoBench/) |
| [**ReactBench-AD**: Do Driving VLAs and World-Action Models React to Imminent Hazards in Their Path?](https://arxiv.org/abs/2611.20011) <!-- paper:arxiv-2611-20011 --> | arXiv 2026 | — |
| [**ReactSim-Bench**: Benchmarking Reactive Behavior World Model Simulation in Autonomous Driving](https://arxiv.org/abs/2606.14058) <!-- paper:arxiv-2606-14058 --> | arXiv 2026 | — |
| [**V2U4Real**: A Real-world Large-scale Dataset for Vehicle-to-UAV Cooperative Perception](https://openaccess.thecvf.com/content/CVPR2026/html/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.html) <!-- paper:arxiv-2603-25275 --> | CVPR 2026 | — |
| [**VehDyn**: A Driving World Model Benchmark for Vehicle Dynamics](https://arxiv.org/abs/2609.33264) <!-- paper:arxiv-2609-33264 --> | arXiv 2026 | — |
| [Advancing Off-Road Autonomous Driving: The Large-Scale ORAD-3D Dataset and Comprehensive Benchmarks](https://arxiv.org/abs/2510.16500) <!-- paper:arxiv-2510-16500 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD?style=flat-square&logo=github&label=Stars)](https://github.com/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD) |
| [**MIPD**: A Multi-Sensory Interactive Perception Dataset for Embodied Intelligent Driving](https://doi.org/10.1109/tits.2025.3593298) <!-- paper:doi-10-1109-tits-2025-3593298 --> | IEEE T-ITS 2025 | [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://github.com/BUCT-IUSRC/Dataset__MIPD) |
| [**MUSES**: The Multi-sensor Semantic Perception Dataset for Driving Under Uncertainty](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7626_ECCV_2024_paper.php) <!-- paper:arxiv-2401-12761 --> | ECCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/timbroed/MUSES?style=flat-square&logo=github&label=Stars)](https://github.com/timbroed/MUSES) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://muses.ethz.ch/) |
| [**OmniDrive**: A Holistic Vision-Language Dataset for Autonomous Driving with Counterfactual Reasoning](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_OmniDrive_A_Holistic_Vision-Language_Dataset_for_Autonomous_Driving_with_Counterfactual_CVPR_2025_paper.html) <!-- paper:omnidrive --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/NVlabs/OmniDrive?style=flat-square&logo=github&label=Stars)](https://github.com/NVlabs/OmniDrive) |
| [**OpenLKA**: An Open Dataset of Lane Keeping Assist from Production Vehicles Under Real-World Driving Conditions](https://doi.org/10.1109/itsc60802.2025.11423194) <!-- paper:doi-10-1109-itsc60802-2025-11423194 --> | ITSC 2025 | [![GitHub stars](https://img.shields.io/github/stars/OpenLKA/OpenLKA?style=flat-square&logo=github&label=Stars)](https://github.com/OpenLKA/OpenLKA) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wangyuhang-cmd.github.io/openlka/) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://openlka.github.io/) |
| [Scaling Up Occupancy-centric Driving Scene Generation: Dataset and Method](https://arxiv.org/abs/2510.22973) <!-- paper:arxiv-2510-22973 --> | arXiv 2025 | — |
| [**UniOcc**: A Unified Benchmark for Occupancy Forecasting and Prediction in Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_UniOcc_A_Unified_Benchmark_for_Occupancy_Forecasting_and_Prediction_in_ICCV_2025_paper.html) <!-- paper:arxiv-2503-24381 --> | ICCV 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://uniocc.github.io/) |
| [A road surface reconstruction dataset for autonomous driving](https://www.nature.com/articles/s41597-024-03261-9) <!-- paper:doi-10-1038-s41597-024-03261-9 --> | Scientific Data 2024 | [![GitHub stars](https://img.shields.io/github/stars/ztsrxh/RSRD_dev_toolkit?style=flat-square&logo=github&label=Stars)](https://github.com/ztsrxh/RSRD_dev_toolkit) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://thu-rsxd.com/rsrd/) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://thu-rsxd.com/dxhdiefb/) |
| [**Cam4DOcc**: Benchmark for Camera-Only 4D Occupancy Forecasting in Autonomous Driving Applications](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_Cam4DOcc_Benchmark_for_Camera-Only_4D_Occupancy_Forecasting_in_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2311-17663 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/haomo-ai/Cam4DOcc?style=flat-square&logo=github&label=Stars)](https://github.com/haomo-ai/Cam4DOcc) |
| [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://proceedings.neurips.cc/paper_files/paper/2024/hash/178f4666a84ecdd61e3b85145ed56484-Abstract-Datasets_and_Benchmarks_Track.html) <!-- paper:arxiv-2410-10738 --> | NeurIPS 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivingdojo.github.io/) |
| [Holistic Autonomous Driving Understanding by Bird's-Eye-View Injected Multi-Modal Large Models](https://openaccess.thecvf.com/content/CVPR2024/html/Ding_Holistic_Autonomous_Driving_Understanding_by_Birds-Eye-View_Injected_Multi-Modal_Large_Models_CVPR_2024_paper.html) <!-- paper:arxiv-2401-00988 --> | CVPR 2024 | — |
| [Interaction of Autonomous and Manually Controlled Vehicles Multiscenario Vehicle Interaction Dataset](https://research.jku.at/en/publications/interaction-of-autonomous-and-manually-controlled-vehicles-multis/) <!-- paper:doi-10-1109-mits-2024-3378114 --> | IEEE Intelligent Transportation Systems Magazine 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://www.jku.at/intelligent-transport-systems/forschung/gefoerderte-forschungsprojekte/iamcv/) |
| [**LaMPilot**: An Open Benchmark Dataset for Autonomous Driving with Language Model Programs](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_LaMPilot_An_Open_Benchmark_Dataset_for_Autonomous_Driving_with_Language_CVPR_2024_paper.html) <!-- paper:lampilot --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/PurdueDigitalTwin/LaMPilot?style=flat-square&logo=github&label=Stars)](https://github.com/PurdueDigitalTwin/LaMPilot) |
| [**LingoQA**: Visual Question Answering for Autonomous Driving](https://doi.org/10.1007/978-3-031-72980-5_15) <!-- paper:lingoqa --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/wayveai/LingoQA?style=flat-square&logo=github&label=Stars)](https://github.com/wayveai/LingoQA) |
| [**Reason2Drive**: Towards Interpretable and Chain-based Reasoning for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3786_ECCV_2024_paper.php) <!-- paper:arxiv-2312-03661 --> | ECCV 2024 | — |
| [Natural-language-driven Simulation Benchmark and Copilot for Efficient Production of Object Interactions in Virtual Road Scenes](https://arxiv.org/abs/2312.04008) <!-- paper:arxiv-2312-04008 --> | arXiv 2023 | — |
| [**NuScenes-MQA**: Integrated Evaluation of Captions and QA for Autonomous Driving Datasets using Markup Annotations](https://arxiv.org/abs/2312.06352) <!-- paper:arxiv-2312-06352 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/turingmotors/NuScenes-MQA?style=flat-square&logo=github&label=Stars)](https://github.com/turingmotors/NuScenes-MQA) |
| [**NuScenes-QA**: A Multi-modal Visual Question Answering Benchmark for Autonomous Driving Scenario](https://arxiv.org/abs/2305.14836) <!-- paper:arxiv-2305-14836 --> | arXiv 2023 | — |
| [**Rank2Tell**: A Multimodal Driving Dataset for Joint Importance Ranking and Reasoning](https://arxiv.org/abs/2309.06597) <!-- paper:arxiv-2309-06597 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://usa.honda-ri.com/rank2tell) |
| [Referring Multi-Object Tracking](https://arxiv.org/abs/2303.03366) <!-- paper:arxiv-2303-03366 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/wudongming97/RMOT?style=flat-square&logo=github&label=Stars)](https://github.com/wudongming97/RMOT) |
| [**NuPlan**: A closed-loop ML-based planning benchmark for autonomous vehicles](https://arxiv.org/abs/2106.11810) <!-- paper:arxiv-2106-11810 --> | arXiv 2021 | [![GitHub stars](https://img.shields.io/github/stars/motional/nuplan-devkit?style=flat-square&logo=github&label=Stars)](https://github.com/motional/nuplan-devkit) |
| [nuScenes: A Multimodal Dataset for Autonomous Driving](https://openaccess.thecvf.com/content_CVPR_2020/html/Caesar_nuScenes_A_Multimodal_Dataset_for_Autonomous_Driving_CVPR_2020_paper.html) <!-- paper:arxiv-1903-11027 --> | CVPR 2020 | [![GitHub stars](https://img.shields.io/github/stars/nutonomy/nuscenes-devkit?style=flat-square&logo=github&label=Stars)](https://github.com/nutonomy/nuscenes-devkit) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://www.nuscenes.org/nuscenes) |
| [**DADA-2000**: Can Driving Accident be Predicted by Driver Attention? Analyzed by A Benchmark](https://arxiv.org/abs/1904.12634) <!-- paper:arxiv-1904-12634 --> | arXiv 2019 | — |
| [Are we ready for autonomous driving? The KITTI vision benchmark suite](https://publikationen.bibliothek.kit.edu/en/1000034452) <!-- paper:doi-10-1109-cvpr-2012-6248074 --> | CVPR 2012 | [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://www.cvlibs.net/datasets/kitti/) |
<!-- topic-datasets-simulation-datasets-and-perception:end -->

<!-- category-datasets-simulation:end -->

<!-- catalog:end -->

<a name="open-source-projects-and-research-resources"></a>

## 🛠️ Open-Source Projects and Research Resources

| Resource | Research use |
| :--- | :--- |
| [CARLA](https://carla.org/) | Urban driving simulation with configurable actors, traffic and sensors. |
| [Eclipse SUMO](https://eclipse.dev/sumo/) | Microscopic traffic simulation and network-level experiments. |
| [HighwayEnv](https://highway-env.farama.org/) | Reinforcement learning benchmarks for tactical driving decisions. |
| [nuPlan devkit](https://github.com/motional/nuplan-devkit) | Real-world planning data and closed-loop evaluation. |
| [NAVSIM](https://github.com/autonomousvision/navsim) | Data-driven non-reactive driving simulation and evaluation. |
| [Bench2Drive](https://github.com/Thinklab-SJTU/Bench2Drive) | Scenario-based closed-loop evaluation in CARLA. |

<a name="contributing-and-updates"></a>

## 🤝 Contributing and Acknowledgments

See the [contribution guide](CONTRIBUTING.md), [classification guide](docs/paper_collection.md) and [automation guide](docs/automation.md). Candidates that need review are tracked in the [review queue](review/pending.json). Use [GitHub Issues](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/issues) for questions and corrections.

The paper table and navigation take inspiration from [World Model](https://github.com/tsinghua-fib-lab/World-Model) and [Awesome Embodied Memory](https://github.com/Iron-LYK/Awesome-Embodied-Memory). Related collections include [Awesome World Models](https://github.com/LMD0311/Awesome-World-Model) and [Awesome Knowledge-driven Autonomous Driving](https://github.com/PJLab-ADG/awesome-knowledge-driven-AD).

<a name="star-history"></a>

## ⭐ Star History

[View the star history](https://www.star-history.com/#13823659884/Awesome-Physical-AI-for-Autonomous-Driving&Date) · [GitHub stargazers](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/stargazers)
