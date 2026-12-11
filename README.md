# Awesome Physical AI for Autonomous Driving

自动驾驶与物理 AI 学术资源库

<!-- stats:start -->
[![GitHub stars](https://img.shields.io/github/stars/13823659884/Awesome-Physical-AI-for-Autonomous-Driving?style=flat-square&logo=github)](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/stargazers) [![Papers and resources: 513](https://img.shields.io/badge/Records-513-blue?style=flat-square)](data/papers.json) ![Last updated: 2026-12-11](https://img.shields.io/badge/Updated-2026--12--11-informational?style=flat-square) [![GitHub Actions status](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml/badge.svg)](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml)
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
**2026-12-11** · 8 entries added.

- [HiP-AD: Hierarchical and Multi-Granularity Planning with Deformable Attention for Autonomous Driving in a Single Decoder](https://openaccess.thecvf.com/content/ICCV2025/html/Tang_HiP-AD_Hierarchical_and_Multi-Granularity_Planning_with_Deformable_Attention_for_Autonomous_ICCV_2025_paper.html) · [Autonomous Driving Paradigms](#category-driving-paradigms)
- [DriveX: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Shi_DriveX_Omni_Scene_Modeling_for_Learning_Generalizable_World_Knowledge_in_ICCV_2025_paper.html) · [World Models for Autonomous Driving](#category-world-model)
- [TAD-E2E: A Large-scale End-to-end Autonomous Driving Dataset](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_TAD-E2E_A_Large-scale_End-to-end_Autonomous_Driving_Dataset_ICCV_2025_paper.html) · [Datasets, Simulation and Benchmarks](#category-datasets-simulation)
- [Fine-Grained Evaluation of Large Vision-Language Models in Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Fine-Grained_Evaluation_of_Large_Vision-Language_Models_in_Autonomous_Driving_ICCV_2025_paper.html) · [Datasets, Simulation and Benchmarks](#category-datasets-simulation)
- [Reasoning-VLA: An Efficient and Spatial-Guided General Vision-Language-Action Reasoning Model for Autonomous Driving](https://proceedings.mlr.press/v306/zhang26ib.html) · [Autonomous Driving Paradigms](#category-driving-paradigms)
<!-- latest:end -->

[Catalog history](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/commits/main/) · [Update runs](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml)

<a name="contents"></a>

## 📑 Table of Contents

[Timeline](#evolution-of-autonomous-driving-and-physical-ai) · [Latest updates](#latest-updates) · [Research resources](#open-source-projects-and-research-resources) · [Contributing](#contributing-and-updates) · [Star history](#star-history)

<!-- toc:start -->
- [📚 Surveys and Foundations](#category-surveys-foundations) (30)
  - [World Models, Physical AI and Embodied AI](#topic-surveys-foundations-world-models-and-physical-ai)
  - [Driving Surveys and Foundations](#topic-surveys-foundations-driving-surveys-and-foundations)
- [🚗 Autonomous Driving Paradigms](#category-driving-paradigms) (105)
  - [Vision–Language–Action Models](#topic-driving-paradigms-vision-language-action)
  - [Language, Knowledge and Reasoning](#topic-driving-paradigms-language-and-knowledge)
  - [Modular, End-to-End and Hybrid Systems](#topic-driving-paradigms-modular-and-end-to-end)
- [⚙️ Vehicle State Estimation and Dynamics](#category-vehicle-dynamics) (4)
  - [Tire–Road Interaction and Friction](#topic-vehicle-dynamics-tire-road-interaction)
  - [Vehicle State Estimation and Dynamics Models](#topic-vehicle-dynamics-states-and-dynamics)
- [🧠 Physics-Informed and Hybrid Learning](#category-physics-informed) (8)
  - [Physics-Informed Networks and Neural Dynamics](#topic-physics-informed-physics-informed-models)
  - [Physics–Data Hybrid and Residual Learning](#topic-physics-informed-hybrid-and-residual)
- [🌍 World Models for Autonomous Driving](#category-world-model) (272)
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
- [📊 Datasets, Simulation and Benchmarks](#category-datasets-simulation) (60)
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

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [A Tutorial on World Models and Physical AI](https://arxiv.org/abs/2606.12783) <!-- paper:arxiv-2606-12783 --> | arXiv 2026 | — | 教程区分以结构化动力学进行显式推演的世界模型和通过学习表征编码预测信息的隐式世界模型，并讨论这两种范式如何用于机器人和自动驾驶等物理 AI 系统。 |
| [**BirdDreams**: Joint Perspective and BEV Video Generation for a Plausible, Reactive Driving World Model](https://arxiv.org/abs/2611.14815) <!-- paper:arxiv-2611-14815 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.nvidia.com/labs/sil/projects/birddreams/) | 本文综述面向自动驾驶的相关研究，涉及自回归预测、鸟瞰图表征。 |
| [World Models for Embodied Intelligence: From Plausible to Controllable to Actionable](https://arxiv.org/abs/2609.16697) <!-- paper:arxiv-2609-16697 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://3dagentworld.github.io/EmbodiedWM/) | 文章从感知上可信、可干预到能支持行动三个层次梳理具身世界模型，分析长时一致性、因果干预、验证和恢复等因素如何影响闭环控制。 |
| [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) <!-- paper:arxiv-2510-16732 --> | arXiv 2025 | — | 本文综述面向自动驾驶的相关研究，涉及反事实场景。 |
| [A Survey of World Models for Autonomous Driving](https://arxiv.org/abs/2501.11260) <!-- paper:arxiv-2501-11260 --> | arXiv 2025 | — | 本文综述面向自动驾驶的相关研究，涉及强化学习、潜空间表征、鸟瞰图表征。 |
| [Aligning Cyber Space With Physical World: A Comprehensive Survey on Embodied AI](https://doi.org/10.1109/tmech.2025.3574943) <!-- paper:doi-10-1109-tmech-2025-3574943 --> | IEEE/ASME T-Mech 2025 | — | 从智能体、环境和交互任务梳理具身智能，讨论仿真训练、感知决策与真实环境部署之间的衔接。 |
| [From 2D to 3D Cognition: A Brief Survey of General World Models](https://arxiv.org/abs/2506.20134) <!-- paper:arxiv-2506-20134 --> | arXiv 2025 | — | 本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。 |
| [The Role of World Models in Shaping Autonomous Driving: A Comprehensive Survey](https://arxiv.org/abs/2502.10498) <!-- paper:driving-world-model-survey --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://github.com/LMD0311/Awesome-World-Model) | 围绕预测输出模态梳理驾驶世界模型，覆盖视频、点云、占据、潜特征和交通地图。 |
| [The Safety Challenge of World Models for Embodied AI Agents: A Review](https://arxiv.org/abs/2510.05865) <!-- paper:arxiv-2510-05865 --> | arXiv 2025 | — | 综述自动驾驶与机器人领域世界模型的安全问题，聚焦场景和控制生成，并通过样本分析归纳模型预测中的常见失效模式。 |
| [Exploring the Interplay Between Video Generation and World Models in Autonomous Driving: A Survey](https://arxiv.org/abs/2411.02914) <!-- paper:arxiv-2411-02914 --> | arXiv 2024 | — | 本文综述面向自动驾驶的相关研究，涉及扩散模型。 |
| [Is Sora a World Simulator? A Comprehensive Survey on General World Models and Beyond](https://arxiv.org/abs/2405.03520) <!-- paper:arxiv-2405-03520 --> | arXiv 2024 | — | 本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。 |
| [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://arxiv.org/abs/2411.14499) <!-- paper:arxiv-2411-14499 --> | arXiv 2024 | — | 本文综述面向自动驾驶的相关研究，涉及视觉语言建模、大语言模型。 |
| [World Models for Autonomous Driving: An Initial Survey](https://arxiv.org/abs/2403.02622) <!-- paper:arxiv-2403-02622 --> | arXiv 2024 | — | 本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。 |
| [Physics-informed machine learning](https://doi.org/10.1038/s42254-021-00314-5) <!-- paper:doi-10-1038-s42254-021-00314-5 --> | Nature Reviews Physics 2021 | — | 综述将方程、约束和守恒规律融入机器学习的方法，介绍物理信息模型在正问题与反问题中的作用。 |
<!-- topic-surveys-foundations-world-models-and-physical-ai:end -->

<!-- topic-surveys-foundations-driving-surveys-and-foundations:start -->

<a name="topic-surveys-foundations-driving-surveys-and-foundations"></a>

### Driving Surveys and Foundations

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Comprehensive Overview and Comparative Assessment of Model-Based Methods for Vehicle State Estimation](https://doi.org/10.31181/rme497) <!-- paper:doi-10-31181-rme497 --> | Reports in Mechanical Engineering 2026 | — | 汇总面向车辆状态估计的模型方法，比较不同物理模型、观测器和传感器配置的适用性。 |
| [Contingency Planning for Safety-Critical Autonomous Vehicles: A Review and Perspectives](https://arxiv.org/abs/2601.14880) <!-- paper:arxiv-2601-14880 --> | arXiv 2026 | — | 论文研究自动驾驶或相关基础方法的研究进展，主要方法是回顾代表性工作与评测体系。 |
| [**KalmanFormer**: using transformer to model the Kalman Gain in Kalman Filters](https://doi.org/10.3389/fnbot.2024.1460255) <!-- paper:doi-10-3389-fnbot-2024-1460255 --> | Frontiers in Neurorobotics 2025 | — | 使用 Transformer 学习卡尔曼滤波中的增益，保留滤波递推结构以处理状态估计中的模型误差。 |
| [Testing and Verification of Connected and Autonomous Vehicles: A Review](https://doi.org/10.3390/electronics14030600) <!-- paper:doi-10-3390-electronics14030600 --> | Electronics 2025 | — | 综述网联自动驾驶系统的测试和验证方法，包括仿真、封闭测试与道路评估。 |
| [A review on estimation of vehicle tyre-road friction](https://doi.org/10.1504/ijhvs.2024.136242) <!-- paper:doi-10-1504-ijhvs-2024-136242 --> | International Journal of Heavy Vehicle Systems 2024 | — | 综述轮胎与路面附着系数估计，梳理利用轮胎响应和路面特征辨识附着能力的技术路线。 |
| [A Survey for Foundation Models in Autonomous Driving](https://arxiv.org/abs/2402.01105) <!-- paper:arxiv-2402-01105 --> | arXiv 2024 | — | 本文综述面向自动驾驶的相关研究，涉及大语言模型、自然语言指令。 |
| [Choose Your Simulator Wisely: A Review on Open-source Simulators for Autonomous Driving](https://doi.org/10.1109/TIV.2024.3374044) <!-- paper:arxiv-2311-11056 --> | IEEE T-IV 2024 | — | 本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。 |
| [End-to-End Autonomous Driving: Challenges and Frontiers](https://doi.org/10.1109/tpami.2024.3435937) <!-- paper:doi-10-1109-tpami-2024-3435937 --> | IEEE TPAMI 2024 | — | 回顾端到端自动驾驶的架构、数据与评测方式，讨论可解释性、鲁棒性和闭环评估难题。 |
| [A Survey on Multimodal Large Language Models for Autonomous Driving](https://arxiv.org/abs/2311.12320) <!-- paper:arxiv-2311-12320 --> | arXiv 2023 | — | 本文综述面向自动驾驶的相关研究，涉及视觉语言建模、大语言模型。 |
| [**LLM4Drive**: A Survey of Large Language Models for Autonomous Driving](https://arxiv.org/abs/2311.01043) <!-- paper:llm4drive --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://github.com/Thinklab-SJTU/Awesome-LLM4AD) | 综述大语言模型在自动驾驶中的研究，讨论它们与视觉基础模型协同完成场景理解和推理的方式。 |
| [Vision Language Models in Autonomous Driving: A Survey and Outlook](https://arxiv.org/abs/2310.14414) <!-- paper:arxiv-2310-14414 --> | arXiv 2023 | — | 本文综述面向自动驾驶的相关研究，涉及视觉语言建模。 |
| [Getting to Know Autonomous Vehicles](https://developer.nvidia.com/blog/getting-to-know-autonomous-vehicles/) <!-- paper:nvidia-getting-to-know-autonomous-vehicles --> | NVIDIA Technical Blog 2022 | — | 面向工程读者介绍自动驾驶系统的数据训练、仿真测试、车载推理与实车数据回流流程。 |
| [A Survey of Autonomous Driving: Common Practices and Emerging Technologies](https://ieeexplore.ieee.org/document/9046805) <!-- paper:doi-10-1109-access-2020-2983149 --> | IEEE Access 2020 | — | 梳理自动驾驶系统的感知、定位、规划和控制环节，比较常见传感器与算法，并讨论端到端学习等新兴路线。 |
| [A Review of Motion Planning Techniques for Automated Vehicles](https://doi.org/10.1109/tits.2015.2498841) <!-- paper:doi-10-1109-tits-2015-2498841 --> | IEEE T-ITS 2016 | — | 回顾自动驾驶运动规划算法，分析图搜索、采样、曲线插值和数值优化等路线及其实时实现。 |
| [A Survey of Motion Planning and Control Techniques for Self-Driving Urban Vehicles](https://doi.org/10.1109/tiv.2016.2578706) <!-- paper:doi-10-1109-tiv-2016-2578706 --> | IEEE T-IV 2016 | — | 综述城市自动驾驶中的路线、行为和运动规划及车辆控制，比较各层常用方法和适用条件。 |
| [Vehicle Dynamics and Control](https://link.springer.com/book/10.1007/978-1-4614-1433-9) <!-- paper:doi-10-1007-978-1-4614-1433-9 --> | Springer 2012 | — | 给出车辆纵向、横向与垂向动力学及轮胎模型的基础知识，介绍车辆控制系统的建模与设计方法。 |
<!-- topic-surveys-foundations-driving-surveys-and-foundations:end -->

<!-- category-surveys-foundations:end -->

<!-- category-driving-paradigms:start -->

<!-- intro-driving-paradigms:start -->

<a name="category-driving-paradigms"></a>
<a name="category-knowledge-driven"></a>

## 🚗 Autonomous Driving Paradigms · 105

Modular and end-to-end systems, knowledge-driven driving, vision–language–action and hybrid architectures.

<!-- intro-driving-paradigms:end -->

<!-- topic-driving-paradigms-vision-language-action:start -->

<a name="topic-driving-paradigms-vision-language-action"></a>

### Vision–Language–Action Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**AutoMoT**: A Unified Vision-Language-Action Model with Asynchronous Mixture -of-Transformers for End-to-End Autonomous Driving](https://proceedings.mlr.press/v306/huang26cb.html) <!-- paper:paper-3571116a062c --> | ICML 2026 | [![GitHub stars](https://img.shields.io/github/stars/OscarHuangWind/AutoMoT?style=flat-square&logo=github&label=Stars)](https://github.com/OscarHuangWind/AutoMoT) | AutoMoT 用逐层共享注意力的混合 Transformer 统一驾驶推理与动作生成，允许各任务按不同频率异步执行。 |
| [Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Drive_My_Way_Preference_Alignment_of_Vision-Language-Action_Model_for_Personalized_CVPR_2026_paper.html) <!-- paper:arxiv-2603-25740 --> | CVPR 2026 | — | 论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。 |
| [**DriveVLA-M0**: Failure-Aware Memory Augmentation for Autonomous Driving](https://arxiv.org/abs/2608.10413) <!-- paper:arxiv-2608-10413 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/ZebinX/DriveVLA-M0?style=flat-square&logo=github&label=Stars)](https://github.com/ZebinX/DriveVLA-M0) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及检索增强。 |
| [**DynVLA**: Learning World Dynamics for Action Reasoning in Autonomous Driving](https://proceedings.mlr.press/v306/shang26f.html) <!-- paper:arxiv-2603-11041 --> | ICML 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yaoyao-jpg.github.io/dynvla) | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模。 |
| [Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving](https://arxiv.org/abs/2612.12009) <!-- paper:arxiv-2612-12009 --> | arXiv 2026 | — | 论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。 |
| [Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving](https://arxiv.org/abs/2612.02720) <!-- paper:arxiv-2612-02720 --> | arXiv 2026 | — | 论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。 |
| [**OpenDriveVLA**: Towards End-to-end Autonomous Driving with Large Vision Language Action Model](https://arxiv.org/abs/2503.23463) <!-- paper:opendrivevla --> | AAAI 2026 | [![GitHub stars](https://img.shields.io/github/stars/DriveVLA/OpenDriveVLA?style=flat-square&logo=github&label=Stars)](https://github.com/DriveVLA/OpenDriveVLA) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivevla.github.io/) | 将 2D 与 3D 实例表示、自车状态和语言指令对齐，建模交通参与者、场景与自车的空间交互。 |
| [**Percept-WAM**: Perception-Enhanced World-Awareness-Action Model for Robust End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Percept-WAM_Perception-Enhanced_World-Awareness-Action_Model_for_Robust_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:arxiv-2511-19221 --> | CVPR 2026 | — | 论文研究驾驶场景理解与决策中的语义推理，主要方法是用语言或视觉语言模型处理驾驶相关信息。 |
| [**Reasoning-VLA**: An Efficient and Spatial-Guided General Vision-Language-Action Reasoning Model for Autonomous Driving](https://proceedings.mlr.press/v306/zhang26ib.html) <!-- paper:paper-bd9464a77644 --> | ICML 2026 | — | 论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。 |
| [**SAMoE-VLA**: A Scene Adaptive Mixture-of-Experts Vision-Language-Action Model for Autonomous Driving](https://arxiv.org/abs/2603.08113) <!-- paper:arxiv-2603-08113 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模、大语言模型、注意力或 Transformer。 |
| [Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving](https://arxiv.org/abs/2610.25734) <!-- paper:arxiv-2610-25734 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wj-cv.github.io/LECDrive/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模。 |
| [Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs](https://arxiv.org/abs/2612.01806) <!-- paper:arxiv-2612-01806 --> | arXiv 2026 | — | 论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。 |
| [**VGGT-VLA-World**: Intent-Conditioned 3D World Evolution for Autonomous Driving](https://arxiv.org/abs/2610.11161) <!-- paper:arxiv-2610-11161 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。 |
| [**WCog-VLA**: A Dual-Level World-Cognitive Vision-Language-Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2607.08375) <!-- paper:arxiv-2607-08375 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及扩散 Transformer、多智能体交互、注意力或 Transformer。 |
| [**Alpamayo-R1**: Bridging Reasoning and Action Prediction for Generalizable Autonomous Driving in the Long Tail](https://arxiv.org/abs/2511.00088) <!-- paper:alpamayo-r1 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/NVlabs/alpamayo?style=flat-square&logo=github&label=Stars)](https://github.com/NVlabs/alpamayo) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://www.nvidia.com/en-us/solutions/autonomous-vehicles/alpamayo/llm-info/) | 把与驾驶行为对齐的因果推理链纳入视觉语言动作模型，用扩散解码器产生轨迹。 |
| [**AutoVLA**: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning](https://doi.org/10.52202/085713-0942) <!-- paper:arxiv-2506-13757 --> | NeurIPS 2025 | [![GitHub stars](https://img.shields.io/github/stars/ucla-mobility/AutoVLA?style=flat-square&logo=github&label=Stars)](https://github.com/ucla-mobility/AutoVLA) | 将视觉语言推理和驾驶动作生成结合，在端到端模型中用强化微调调节推理与直接动作生成。 |
| [**VLA-MP**: A Vision-Language-Action Framework for Multimodal Perception and Physics-Constrained Action Generation in Autonomous Driving](https://doi.org/10.3390/s25196163) <!-- paper:doi-10-3390-s25196163 --> | Sensors 2025 | — | 将多模态感知与视觉语言动作框架结合，对生成的自动驾驶动作施加物理约束。 |
<!-- topic-driving-paradigms-vision-language-action:end -->

<!-- topic-driving-paradigms-language-and-knowledge:start -->

<a name="topic-driving-paradigms-language-and-knowledge"></a>

### Language, Knowledge and Reasoning

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**CoDriveD2T**: A Decision-to-Trajectory Grounding Framework for LLM-Based Cooperative Autonomous Driving](https://arxiv.org/abs/2612.09397) <!-- paper:arxiv-2612-09397 --> | arXiv 2026 | — | 论文研究驾驶场景理解与决策中的语义推理，主要方法是用语言或视觉语言模型处理驾驶相关信息。 |
| [**KnowVal**: A Knowledge-Augmented and Value-Guided Autonomous Driving System](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_KnowVal_A_Knowledge-Augmented_and_Value-Guided_Autonomous_Driving_System_CVPR_2026_paper.html) <!-- paper:knowval --> | CVPR 2026 | — | 把交通法规、防御性驾驶原则和伦理规范组织进知识图谱，按当前驾驶场景检索相关知识。 |
| [**LWDrive**: Layer-Wise World-Model-Guided Vision-Language Model Planning for Autonomous Driving](https://arxiv.org/abs/2606.29879) <!-- paper:arxiv-2606-29879 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。 |
| [**SpaceDrive**: Infusing Spatial Awareness into VLM-based Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Li_SpaceDrive_Infusing_Spatial_Awareness_into_VLM-based_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:arxiv-2512-10719 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/zhenghao2519/SpaceDrive?style=flat-square&logo=github&label=Stars)](https://github.com/zhenghao2519/SpaceDrive) | SpaceDrive 用统一的位置编码表示多视角深度、自车历史状态和指令中的三维坐标，使视觉语言模型能联合处理空间与语义信息，并直接回归轨迹坐标。 |
| [Spatial Retrieval Augmented Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Jia_Spatial_Retrieval_Augmented_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:spatial-rag-driving --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/SpatialRetrievalAD/End2End-Planning?style=flat-square&logo=github&label=Stars)](https://github.com/SpatialRetrievalAD/End2End-Planning) | 用可检索的历史空间信息补充当前感知范围之外或受遮挡的道路区域。 |
| [**VGGDrive**: Empowering Vision-Language Models with Cross-View Geometric Grounding for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_VGGDrive_Empowering_Vision-Language_Models_with_Cross-View_Geometric_Grounding_for_Autonomous_CVPR_2026_paper.html) <!-- paper:arxiv-2602-20794 --> | CVPR 2026 | — | 论文研究驾驶场景理解与决策中的语义推理，主要方法是用语言或视觉语言模型处理驾驶相关信息。 |
| [VLMs Guided Interpretable Decision Making in Autonomous Driving](https://openaccess.thecvf.com/content/WACV2026/html/Hu_VLMs_Guided_Interpretable_Decision_Making_in_Autonomous_Driving_WACV_2026_paper.html) <!-- paper:arxiv-2511-13881 --> | WACV 2026 | — | 论文先评估视觉语言模型直接作驾驶决策的可靠性，再用模型生成结构化场景描述来增强视觉输入。 |
| [**DriveMLM**: Aligning Multi-Modal Large Language Models with Behavioral Planning States for Autonomous Driving](https://doi.org/10.1007/s44267-025-00095-w) <!-- paper:arxiv-2312-09245 --> | Visual Intelligence 2025 | — | DriveMLM 将多模态大模型的输出对齐到现有行为规划器的离散状态，让模型在闭环仿真中生成驾驶决策及对应语言解释。 |
| [**DriveVLM**: The Convergence of Autonomous Driving and Large Vision-Language Models](https://proceedings.mlr.press/v270/tian25c.html) <!-- paper:drivevlm --> | CoRL 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://tsinghua-mars-lab.github.io/DriveVLM/) | 将视觉语言推理拆成场景描述、分析和分层规划，以处理复杂城市交通情形。 |
| [**Occ-LLM**: Enhancing Autonomous Driving with Occupancy-Based Large Language Models](https://arxiv.org/abs/2502.06419) <!-- paper:arxiv-2502-06419 --> | arXiv 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。 |
| [**OmniDrive-R1**: Reinforcement-driven Interleaved Multi-modal Chain-of-Thought for Trustworthy Vision-Language Autonomous Driving](https://arxiv.org/abs/2512.14044) <!-- paper:omnidrive-r1 --> | arXiv 2025 | — | 将视觉定位与文字推理交织，模型可在推理过程中放大关键区域来减少对象幻觉。 |
| [**ORION**: A Holistic End-to-End Autonomous Driving Framework by Vision-Language Instructed Action Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Fu_ORION_A_Holistic_End-to-End_Autonomous_Driving_Framework_by_Vision-Language_Instructed_ICCV_2025_paper.html) <!-- paper:arxiv-2503-19755 --> | ICCV 2025 | — | 论文研究驾驶场景理解与决策中的语义推理，主要方法是用语言或视觉语言模型处理驾驶相关信息。 |
| [**ReAL-AD**: Towards Human-Like Reasoning in End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_ReAL-AD_Towards_Human-Like_Reasoning_in_End-to-End_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:paper-fe5b1820ca14 --> | ICCV 2025 | — | ReAL-AD 将驾驶过程分成策略、决策和操作三个层级，让视觉语言模型辅助理解场景和形成高层决策。 |
| [**AD-H**: Language-guided Autonomous Driving with Hierarchical Agents](https://arxiv.org/abs/2406.03474) <!-- paper:arxiv-2406-03474 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/zhangzaibin/AD-H?style=flat-square&logo=github&label=Stars)](https://github.com/zhangzaibin/AD-H) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及多智能体交互、层级或多尺度建模。 |
| [**BEV-TSR**: Text-Scene Retrieval in BEV Space for Autonomous Driving](https://arxiv.org/abs/2401.01065) <!-- paper:arxiv-2401-01065 --> | arXiv 2024 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及鸟瞰图表征。 |
| [Delving into Multi-modal Multi-task Foundation Models for Road Scene Understanding: From Learning Paradigm Perspectives](https://arxiv.org/abs/2402.02968) <!-- paper:arxiv-2402-02968 --> | arXiv 2024 | — | 论文研究驾驶场景的推理与知识利用。 |
| [**DiLu**: A Knowledge-Driven Approach to Autonomous Driving with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2024/hash/93c936b9e492def9c00782cab79dbc6d-Abstract-Conference.html) <!-- paper:dilu --> | ICLR 2024 | [![GitHub stars](https://img.shields.io/github/stars/PJLab-ADG/DiLu?style=flat-square&logo=github&label=Stars)](https://github.com/PJLab-ADG/DiLu) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/DiLu/) | 把交互环境、常识推理、反思和经验记忆结合成语言模型驾驶智能体。 |
| [**DriveGenVLM**: Real-world Video Generation for Vision Language Model based Autonomous Driving](https://arxiv.org/abs/2408.16647) <!-- paper:arxiv-2408-16647 --> | arXiv 2024 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及视觉语言建模。 |
| [**DriveGPT4**: Interpretable End-to-end Autonomous Driving via Large Language Model](https://doi.org/10.1109/lra.2024.3440097) <!-- paper:drivegpt4 --> | IEEE RA-L 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://tonyxuqaq.github.io/projects/DriveGPT4/) | 利用驾驶视频和文本问题解释自车行为，同时预测低层车辆控制信号。 |
| [**DriveLM**: Driving with Graph Visual Question Answering](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6870_ECCV_2024_paper.php) <!-- paper:drivelm --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/DriveLM?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/DriveLM) | 把感知、预测与规划问答组织成图结构以表示多步驾驶推理。 |
| [Driving Everywhere with Large Language Model Policy Adaptation](https://openaccess.thecvf.com/content/CVPR2024/html/Li_Driving_Everywhere_with_Large_Language_Model_Policy_Adaptation_CVPR_2024_paper.html) <!-- paper:llada --> | CVPR 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://boyiliee.github.io/llada/) | 利用大语言模型解读当地驾驶手册，把交通规则转成适用于新环境的行为与规划建议。 |
| [Driving Style Alignment for LLM-powered Driver Agent](https://arxiv.org/abs/2403.11368) <!-- paper:arxiv-2403-11368 --> | arXiv 2024 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型、自然语言指令。 |
| [Driving through the Concept Gridlock: Unraveling Explainability Bottlenecks in Automated Driving](https://openaccess.thecvf.com/content/WACV2024/html/Echterhoff_Driving_Through_the_Concept_Gridlock_Unraveling_Explainability_Bottlenecks_in_Automated_WACV_2024_paper.html) <!-- paper:arxiv-2310-16639 --> | WACV 2024 | — | 论文研究驾驶场景中的语言理解、解释或问答。 |
| [**DriVLMe**: Enhancing LLM-based Autonomous Driving Agents with Embodied and Social Experiences](https://arxiv.org/abs/2406.03008) <!-- paper:arxiv-2406-03008 --> | arXiv 2024 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [Editable Scene Simulation for Autonomous Driving via Collaborative LLM-Agents](https://openaccess.thecvf.com/content/CVPR2024/html/Wei_Editable_Scene_Simulation_for_Autonomous_Driving_via_Collaborative_LLM-Agents_CVPR_2024_paper.html) <!-- paper:arxiv-2402-05746 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/yifanlu0227/ChatSim?style=flat-square&logo=github&label=Stars)](https://github.com/yifanlu0227/ChatSim) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yifanlu0227.github.io/ChatSim/) | ChatSim 让用户用自然语言编辑三维驾驶场景，通过协作语言智能体解析编辑意图并调用渲染与资产工具，生成可控的多摄像头画面。 |
| [GPT-4 Enhanced Multimodal Grounding for Autonomous Driving: Leveraging Cross-Modal Attention with Large Language Models](https://doi.org/10.1016/j.commtr.2023.100116) <!-- paper:arxiv-2312-03543 --> | Communications in Transportation Research 2024 | — | 论文研究驾驶场景中的语言理解、解释或问答，摘要涉及大语言模型。 |
| [**LangProp**: A code optimization framework using Large Language Models applied to driving](https://arxiv.org/abs/2401.10314) <!-- paper:arxiv-2401-10314 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/shuishida/LangProp?style=flat-square&logo=github&label=Stars)](https://github.com/shuishida/LangProp) | 论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型、强化学习。 |
| [Large Language Models Powered Context-aware Motion Prediction in Autonomous Driving](https://arxiv.org/abs/2403.11057) <!-- paper:arxiv-2403-11057 --> | arXiv 2024 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及大语言模型。 |
| [**LimSim++**: A Closed-Loop Platform for Deploying Multimodal LLMs in Autonomous Driving](https://arxiv.org/abs/2402.01246) <!-- paper:arxiv-2402-01246 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/limsim-plus/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。 |
| [**LMDrive**: Closed-Loop End-to-End Driving with Large Language Models](https://openaccess.thecvf.com/content/CVPR2024/html/Shao_LMDrive_Closed-Loop_End-to-End_Driving_with_Large_Language_Models_CVPR_2024_paper.html) <!-- paper:lmdrive --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/opendilab/LMDrive?style=flat-square&logo=github&label=Stars)](https://github.com/opendilab/LMDrive) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://hao-shao.com/projects/lmdrive.html) | 综合多模态传感器与自然语言指令，实现闭环端到端驾驶。 |
| [Prompting Multi-Modal Tokens to Enhance End-to-End Autonomous Driving Imitation Learning with LLMs](https://arxiv.org/abs/2404.04869) <!-- paper:arxiv-2404-04869 --> | arXiv 2024 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型、模仿学习。 |
| [**RAG-Driver**: Generalisable Driving Explanations with Retrieval-Augmented In-Context Learning in Multi-Modal Large Language Model](https://arxiv.org/abs/2402.10828) <!-- paper:arxiv-2402-10828 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/YuanJianhao508/RAG-Driver?style=flat-square&logo=github&label=Stars)](https://github.com/YuanJianhao508/RAG-Driver) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yuanjianhao508.github.io/RAG-Driver/) | RAG-Driver 为驾驶解释引入检索增强的上下文学习，借助相似场景与历史说明，帮助多模态模型为新场景产生更有依据的行为解释。 |
| [Tokenize the World into Object-level Knowledge to Address Long-tail Events in Autonomous Driving](https://arxiv.org/abs/2407.00959) <!-- paper:arxiv-2407-00959 --> | arXiv 2024 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。 |
| [**VLM-Auto**: VLM-based Autonomous Driving Assistant with Human-like Behavior and Understanding for Complex Road Scenes](https://arxiv.org/abs/2405.05885) <!-- paper:arxiv-2405-05885 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/ZionGo6/VLM-Auto?style=flat-square&logo=github&label=Stars)](https://github.com/ZionGo6/VLM-Auto) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。 |
| [A Language Agent for Autonomous Driving](https://arxiv.org/abs/2311.10813) <!-- paper:arxiv-2311-10813 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及分步推理、大语言模型。 |
| [**ADAPT**: Action-aware Driving Caption Transformer](https://doi.org/10.1109/icra48891.2023.10160326) <!-- paper:adapt --> | ICRA 2023 | [![GitHub stars](https://img.shields.io/github/stars/jxbbb/ADAPT?style=flat-square&logo=github&label=Stars)](https://github.com/jxbbb/ADAPT) | 用共享视频表示联合学习车辆控制预测与驾驶行为描述。 |
| [Applications of Large Scale Foundation Models for Autonomous Driving](https://arxiv.org/abs/2311.12144) <!-- paper:arxiv-2311-12144 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。 |
| [**DRAMA**: Joint Risk Localization and Captioning in Driving](https://openaccess.thecvf.com/content/WACV2023/html/Malla_DRAMA_Joint_Risk_Localization_and_Captioning_in_Driving_WACV_2023_paper.html) <!-- paper:arxiv-2209-10767 --> | WACV 2023 | — | DRAMA 让模型同时定位可能影响自车行为的风险对象，并用自然语言说明风险原因。 |
| [Drive as You Speak: Enabling Human-Like Interaction with Large Language Models in Autonomous Vehicles](https://arxiv.org/abs/2309.10228) <!-- paper:arxiv-2309-10228 --> | arXiv 2023 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。 |
| [Drive Like a Human: Rethinking Autonomous Driving with Large Language Models](https://arxiv.org/abs/2307.07162) <!-- paper:arxiv-2307-07162 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。 |
| [Driving with LLMs: Fusing Object-Level Vector Modality for Explainable Autonomous Driving](https://arxiv.org/abs/2310.01957) <!-- paper:arxiv-2310-01957 --> | arXiv 2023 | — | 论文研究驾驶场景中的语言理解、解释或问答，摘要涉及大语言模型。 |
| [Evaluation of Large Language Models for Decision Making in Autonomous Driving](https://arxiv.org/abs/2312.06351) <!-- paper:arxiv-2312-06351 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型、交通规范。 |
| [**GPT-Driver**: Learning to Drive with GPT](https://arxiv.org/abs/2310.01415) <!-- paper:gpt-driver --> | NeurIPS Workshop 2023 | [![GitHub stars](https://img.shields.io/github/stars/PointsCoder/GPT-Driver?style=flat-square&logo=github&label=Stars)](https://github.com/PointsCoder/GPT-Driver) | 将运动规划改写为语言建模任务，用文本标记表达规划输入和轨迹坐标。 |
| [**HiLM-D**: Enhancing MLLMs with Multi-Scale High-Resolution Details for Autonomous Driving](https://arxiv.org/abs/2309.05186) <!-- paper:arxiv-2309-05186 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模、大语言模型、层级或多尺度建模。 |
| [Human-Centric Autonomous Systems With LLMs for User Command Reasoning](https://arxiv.org/abs/2311.08206) <!-- paper:arxiv-2311-08206 --> | arXiv 2023 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。 |
| [**LanguageMPC**: Large Language Models as Decision Makers for Autonomous Driving](https://arxiv.org/abs/2310.03026) <!-- paper:languagempc --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://sites.google.com/view/llm-mpc) | 让语言模型对复杂交通情形作高层决策，再把结果映射为低层控制器的参数和指令。 |
| [**LLM-Assist**: Enhancing Closed-Loop Planning with Language-Based Reasoning](https://arxiv.org/abs/2401.00125) <!-- paper:arxiv-2401-00125 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://llmassist.github.io/) | 论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。 |
| [On the Road with GPT-4V(ision): Early Explorations of Visual-Language Model on Autonomous Driving](https://arxiv.org/abs/2311.05332) <!-- paper:arxiv-2311-05332 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。 |
| [Personalized Autonomous Driving with Large Language Models: Field Experiments](https://arxiv.org/abs/2312.09397) <!-- paper:arxiv-2312-09397 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。 |
| [Prospective Role of Foundation Models in Advancing Autonomous Vehicles](https://arxiv.org/abs/2405.02288) <!-- paper:arxiv-2405-02288 --> | arXiv 2023 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及自监督或无监督学习、自然语言指令。 |
| [Receive, Reason, and React: Drive as You Say with Large Language Models in Autonomous Vehicles](https://arxiv.org/abs/2310.08034) <!-- paper:arxiv-2310-08034 --> | arXiv 2023 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。 |
| [**SurrealDriver**: Designing LLM-powered Generative Driver Agent Framework based on Human Drivers' Driving-thinking Data](https://arxiv.org/abs/2309.13193) <!-- paper:arxiv-2309-13193 --> | arXiv 2023 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及分步推理、大语言模型、自然语言指令。 |
| [Towards Knowledge-driven Autonomous Driving](https://arxiv.org/abs/2312.04316) <!-- paper:arxiv-2312-04316 --> | arXiv 2023 | — | 论文总结知识驱动自动驾驶的三个组成部分，包括数据集与评测、交互环境和驾驶智能体，并讨论如何把知识与推理接入现有驾驶系统。 |
| [Predicting the Driver's Focus of Attention: the DR(eye)VE Project](https://doi.org/10.1109/TPAMI.2018.2845370) <!-- paper:arxiv-1705-03854 --> | IEEE TPAMI 2019 | — | DR(eye)VE 为实拍驾驶画面提供驾驶员眼动标注，研究如何结合道路视频中的多种线索预测驾驶员的关注区域。 |
| [**Talk2Car**: Taking Control of Your Self-Driving Car](https://aclanthology.org/D19-1215/) <!-- paper:talk2car --> | EMNLP-IJCNLP 2019 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://macchina-ai.cs.kuleuven.be/) | 把自然语言乘客指令与街景中所指对象配对，建立自动驾驶环境中的视觉指代数据集。 |
| [Textual Explanations for Self-Driving Vehicles](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Jinkyu_Kim_Textual_Explanations_for_ECCV_2018_paper.php) <!-- paper:arxiv-1807-11546 --> | ECCV 2018 | [![GitHub stars](https://img.shields.io/github/stars/JinkyuKimUCB/explainable-deep-driving?style=flat-square&logo=github&label=Stars)](https://github.com/JinkyuKimUCB/explainable-deep-driving) | 论文训练驾驶模型同时产生车辆控制与自然语言解释，并通过自车注意和解释注意之间的对齐，让解释与模型用于驾驶决策的视觉线索相关。 |
<!-- topic-driving-paradigms-language-and-knowledge:end -->

<!-- topic-driving-paradigms-modular-and-end-to-end:start -->

<a name="topic-driving-paradigms-modular-and-end-to-end"></a>

### Modular, End-to-End and Hybrid Systems

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**AD-E2E-JEPA**: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving](https://arxiv.org/abs/2609.34085) <!-- paper:arxiv-2609-34085 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/HaoranZhuExplorer/AD-E2E-JEPA?style=flat-square&logo=github&label=Stars)](https://github.com/HaoranZhuExplorer/AD-E2E-JEPA) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自车动作或轨迹条件。 |
| [**CodeWAM**: A Code World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.32483) <!-- paper:arxiv-2611-32483 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**Drive-JEPA**: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving](https://arxiv.org/abs/2601.22032) <!-- paper:arxiv-2601-22032 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及自监督或无监督学习、注意力或 Transformer。 |
| [**Latent-WAM++**: Shaping World and Action Representations for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.10632) <!-- paper:arxiv-2611-10632 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律。 |
| [**Latent-WAM**: Latent World Action Modeling for End-to-End Autonomous Driving](https://arxiv.org/abs/2603.24581) <!-- paper:arxiv-2603-24581 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/yukki555/Latent-WAM?style=flat-square&logo=github&label=Stars)](https://github.com/yukki555/Latent-WAM) | 论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。 |
| [**ManeuverFlow**: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving](https://arxiv.org/abs/2610.13409) <!-- paper:arxiv-2610-13409 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/wyh-autonomy/maneuverflow?style=flat-square&logo=github&label=Stars)](https://github.com/wyh-autonomy/maneuverflow) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及高斯溅射。 |
| [**PlanWAM**: Planning-Shaped Future Representations for End-to-End Autonomous Driving](https://arxiv.org/abs/2610.11382) <!-- paper:arxiv-2610-11382 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。 |
| [**RiSE-Drive**: Risk-Sensitive Long-Horizon Candidate Evaluation for End-to-End Autonomous Driving](https://doi.org/10.1145/3767308.3836337) <!-- paper:arxiv-2611-13790 --> | ACM MM 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**RoXDrive**: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts](https://arxiv.org/abs/2609.36851) <!-- paper:arxiv-2609-36851 --> | arXiv 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及强化学习。 |
| [**SimWAM**: A Simple World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2608.07468) <!-- paper:arxiv-2608-07468 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/H-EmbodVis/SimWAM?style=flat-square&logo=github&label=Stars)](https://github.com/H-EmbodVis/SimWAM) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及流匹配、强化学习。 |
| [**SV-WAM**: An Efficient Surround-View World-Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2609.03602) <!-- paper:arxiv-2609-03602 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://jinyangwang427.github.io/SV-WAM/) | 论文对道路场景的视觉演化进行生成或预测。 |
| [**V2X-WAM**: A Cooperative World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2609.37098) <!-- paper:arxiv-2609-37098 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**CorrectAD**: A Self-Correcting Agentic System to Improve End-to-end Planning in Autonomous Driving](https://arxiv.org/abs/2511.13297) <!-- paper:arxiv-2511-13297 --> | arXiv 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及扩散模型。 |
| [Drive&amp;Gen: Co-Evaluating End-to-End Driving and Video Generation Models](https://arxiv.org/abs/2510.06209) <!-- paper:arxiv-2510-06209 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**HiP-AD**: Hierarchical and Multi-Granularity Planning with Deformable Attention for Autonomous Driving in a Single Decoder](https://openaccess.thecvf.com/content/ICCV2025/html/Tang_HiP-AD_Hierarchical_and_Multi-Granularity_Planning_with_Deformable_Attention_for_Autonomous_ICCV_2025_paper.html) <!-- paper:paper-49906ab05f4b --> | ICCV 2025 | — | 论文研究自动驾驶系统如何组织感知、预测与决策，主要方法是设计驾驶系统架构，定义驾驶任务之间的连接方式。 |
| [**LORD**: Large Models based Opposite Reward Design for Autonomous Driving](https://openaccess.thecvf.com/content/WACV2025/html/Ye_LORD_Large_Models_Based_Opposite_Reward_Design_for_Autonomous_Driving_WACV_2025_paper.html) <!-- paper:arxiv-2403-18965 --> | WACV 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、模仿学习。 |
| [Navigation-Guided Sparse Scene Representation for End-to-End Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2025/hash/47cf6de08432fb54ffd6b44fc1260413-Abstract-Conference.html) <!-- paper:arxiv-2409-18341 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/PeidongLi/SSR?style=flat-square&logo=github&label=Stars)](https://github.com/PeidongLi/SSR) | 论文学习驾驶环境的状态及其演化规律。 |
| [**TeraSim-World**: Worldwide Safety-Critical Data Synthesis for End-to-End Autonomous Driving](https://arxiv.org/abs/2509.13164) <!-- paper:arxiv-2509-13164 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**UniUGP**: Unifying Understanding, Generation, and Planing For End-to-end Autonomous Driving](https://arxiv.org/abs/2512.09864) <!-- paper:arxiv-2512-09864 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及分步推理、视觉语言动作建模、视觉语言建模。 |
| [**DME-Driver**: Integrating Human Decision Logic and 3D Scene Perception in Autonomous Driving](https://arxiv.org/abs/2401.03641) <!-- paper:arxiv-2401-03641 --> | arXiv 2024 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。 |
| [Embodied Understanding of Driving Scenarios](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7908_ECCV_2024_paper.php) <!-- paper:arxiv-2403-04593 --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/ELM?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/ELM) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。 |
| [Forging Vision Foundation Models for Autonomous Driving: Challenges, Methodologies, and Opportunities](https://arxiv.org/abs/2401.08045) <!-- paper:arxiv-2401-08045 --> | arXiv 2024 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及高斯溅射、神经辐射场。 |
| [Unleashing Generalization of End-to-End Autonomous Driving with Controllable Long Video Generation](https://arxiv.org/abs/2406.01349) <!-- paper:arxiv-2406-01349 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://westlake-autolab.github.io/delphi.github.io/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型。 |
| [**VLP**: Vision Language Planning for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Pan_VLP_Vision_Language_Planning_for_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2401-05577 --> | CVPR 2024 | — | VLP 将语言提供的场景语义用于驾驶规划，探索语言监督对视觉表示、长尾场景理解和自车运动预测的帮助。 |
| [Addressing Limitations of State-Aware Imitation Learning for Autonomous Driving](https://arxiv.org/abs/2310.20650) <!-- paper:arxiv-2310-20650 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及注意力或 Transformer。 |
| [Can you text what is happening? Integrating pre-trained language encoders into trajectory prediction models for autonomous driving](https://arxiv.org/abs/2309.05282) <!-- paper:arxiv-2309-05282 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [Drive Anywhere: Generalizable End-to-end Autonomous Driving with Multi-modal Foundation Models](https://arxiv.org/abs/2310.17642) <!-- paper:arxiv-2310-17642 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drive-anywhere.github.io/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。 |
| [Language Prompt for Autonomous Driving](https://arxiv.org/abs/2309.04379) <!-- paper:arxiv-2309-04379 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自然语言指令、注意力或 Transformer。 |
| [Planning-oriented Autonomous Driving (**UniAD**)](https://openaccess.thecvf.com/content/CVPR2023/html/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.html) <!-- paper:arxiv-2212-10156 --> | CVPR 2023 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/UniAD?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/UniAD) | 以车辆规划为目标组织感知与预测任务，通过查询在跟踪、地图、运动预测、占用预测与规划模块间传递信息。 |
| [**Talk2BEV**: Language-enhanced Bird's-eye View Maps for Autonomous Driving](https://arxiv.org/abs/2310.02251) <!-- paper:arxiv-2310-02251 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/llmbev/talk2bev?style=flat-square&logo=github&label=Stars)](https://github.com/llmbev/talk2bev) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://llmbev.github.io/talk2bev/) | Talk2BEV 在鸟瞰场景表示中融合图像和语言信息，使视觉语言模型能回答关于场景空间关系和驾驶决策的问题，并提供基于 nuScenes 的评测。 |
| [**VAD**: Vectorized Scene Representation for Efficient Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_VAD_Vectorized_Scene_Representation_for_Efficient_Autonomous_Driving_ICCV_2023_paper.html) <!-- paper:arxiv-2303-12077 --> | ICCV 2023 | [![GitHub stars](https://img.shields.io/github/stars/hustvl/VAD?style=flat-square&logo=github&label=Stars)](https://github.com/hustvl/VAD) | 将道路和交通参与者表示为向量化场景元素，通过对预测轨迹和地图元素建模为驾驶规划提供约束。 |
| [Grounding Human-to-Vehicle Advice for Self-driving Vehicles](https://openaccess.thecvf.com/content_CVPR_2019/html/Kim_Grounding_Human-To-Vehicle_Advice_for_Self-Driving_Vehicles_CVPR_2019_paper.html) <!-- paper:arxiv-1911-06978 --> | CVPR 2019 | — | 将人提供的自然语言驾驶建议编码进车辆控制模型，并把面向驾驶目标的建议和指向视觉刺激的提醒分别处理。 |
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

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Road friction coefficient estimation under low longitudinal, lateral and combined excitation](https://doi.org/10.1016/j.conengprac.2023.105742) <!-- paper:doi-10-1016-j-conengprac-2023-105742 --> | Control Engineering Practice 2024 | — | 研究低纵向、低横向和联合激励下的路面附着估计，分析不同激励条件对摩擦参数识别的影响。 |
| [Research on the Estimation Method of Road Friction Coefficient Ahead Based on Point Cloud Reflection Properties](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154033084921009086)<br>基于点云反射特性的前方道路附着系数估计方法研究 <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-10-011 --> | 汽车工程 2024 | — | 从车载激光雷达点云提取反射特征，通过识别前方道路材质估计峰值附着系数。 |
<!-- topic-vehicle-dynamics-tire-road-interaction:end -->

<!-- topic-vehicle-dynamics-states-and-dynamics:start -->

<a name="topic-vehicle-dynamics-states-and-dynamics"></a>

### Vehicle State Estimation and Dynamics Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Four-Wheeled Vehicle Sideslip Angle Estimation: A Machine Learning-Based Technique for Real-Time Virtual Sensor Development](https://doi.org/10.3390/app14031036) <!-- paper:doi-10-3390-app14031036 --> | Applied Sciences 2024 | — | 使用数据驱动虚拟传感器根据车辆可测信号实时估计质心侧偏角。 |
| [Nonlinear Robust Fusion Estimation of Centroid Sideslip Angle and Tire Lateral Forces for Four-wheel-drive Electric Vehicles](https://qikan.cmes.org/zgjxgc/CN/abstract/abstract66142.shtml)<br>四轮驱动电动汽车质心侧偏角与轮胎侧向力非线性鲁棒融合估计 <!-- paper:doi-10-3969-j-issn-1004-132x-2022-22-004 --> | 中国机械工程 2022 | — | 针对侧偏角和轮胎侧向力难以直接测量的问题，将带遗忘因子的递归最小二乘法与鲁棒容积卡尔曼滤波结合进行联合估计。 |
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

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Physics-informed adaptive deep Koopman operator modeling for autonomous vehicle dynamics](https://doi.org/10.1016/j.aei.2025.104274) <!-- paper:doi-10-1016-j-aei-2025-104274 --> | Advanced Engineering Informatics 2026 | — | 结合车辆动力学先验与自适应深度 Koopman 算子，在提升空间预测自主车辆的非线性动力学。 |
| [Deep Dynamics: Vehicle Dynamics Modeling With a Physics-Constrained Neural Network for Autonomous Racing](https://doi.org/10.1109/lra.2024.3388847) <!-- paper:arxiv-2312-04374 --> | IEEE RA-L 2024 | [![GitHub stars](https://img.shields.io/github/stars/linklab-uva/deep-dynamics?style=flat-square&logo=github&label=Stars)](https://github.com/linklab-uva/deep-dynamics) | 将车辆动力学约束融入神经网络，通过真实赛车数据辨识动力学参数并预测车辆状态演化。 |
| [**EV-PINN**: A Physics-Informed Neural Network for Predicting Electric Vehicle Dynamics](https://arxiv.org/abs/2411.14691) <!-- paper:arxiv-2411-14691 --> | arXiv 2024 | — | 将电动车动力学方程引入物理信息神经网络，用于预测车辆动态响应。 |
| [Vehicle single track modeling using physics guided neural differential equations](https://arxiv.org/abs/2403.11648) <!-- paper:arxiv-2403-11648 --> | arXiv 2024 | — | 将单轨车辆动力学与神经微分方程结合，使学习模型能够保留车辆状态演化的物理结构。 |
<!-- topic-physics-informed-physics-informed-models:end -->

<!-- topic-physics-informed-hybrid-and-residual:start -->

<a name="topic-physics-informed-hybrid-and-residual"></a>

### Physics–Data Hybrid and Residual Learning

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Physics-guided online adaptive vehicle dynamics modeling via decoupled residual learning](https://doi.org/10.1177/09544070261463672) <!-- paper:doi-10-1177-09544070261463672 --> | Proc. IMechE Part D 2026 | — | 以物理车辆模型为基线，用解耦残差和在线适应机制校正车辆动力学预测。 |
| [A hybrid physics-data driven approach for vehicle dynamics state estimation](https://www.sciencedirect.com/science/article/abs/pii/S0888327024011488) <!-- paper:doi-10-1016-j-ymssp-2024-112249 --> | Mechanical Systems and Signal Processing 2025 | — | 面向车辆动力学状态估计，结合物理模型与数据驱动模块，以利用模型先验和观测信息。 |
| [Moving-Window Integrated Physics-Data-Based Modeling of Four-Wheel Vehicle Lateral Dynamics](https://doi.org/10.1007/s42154-024-00327-7) <!-- paper:doi-10-1007-s42154-024-00327-7 --> | Automotive Innovation 2025 | — | 利用移动窗口融合车辆物理模型和数据驱动建模，描述四轮车辆的横向动力学。 |
| [Uncertainty-Aware Hybrid Machine Learning in Virtual Sensors for Vehicle Sideslip Angle Estimation](https://doi.org/10.1109/iv64158.2025.11097574) <!-- paper:doi-10-1109-iv64158-2025-11097574 --> | IEEE IV 2025 | — | 研究车辆质心侧偏角的虚拟传感器，通过混合机器学习估计侧偏角，并给出估计不确定性。 |
<!-- topic-physics-informed-hybrid-and-residual:end -->

<!-- category-physics-informed:end -->

<!-- category-world-model:start -->

<!-- intro-world-model:start -->

<a name="category-world-model"></a>

## 🌍 World Models for Autonomous Driving · 272

Driving-scene prediction and generation in video, occupancy, BEV, 3D/4D geometry and learned latent states.

<!-- intro-world-model:end -->

<!-- topic-world-model-physics-aware:start -->

<a name="topic-world-model-physics-aware"></a>

### Physics-Aware World Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Directional Pullback Regularization for Long-Horizon Rollout of Latent World Models in Autonomous Driving](https://arxiv.org/abs/2610.16139) <!-- paper:arxiv-2610-16139 --> | arXiv 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及自车动作或轨迹条件。 |
| [Ego-Dynamics-Augmented World Model for Autonomous Driving with Zero-Shot Cross-Embodiment Adaptation](https://arxiv.org/abs/2607.13410) <!-- paper:arxiv-2607-13410 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及鸟瞰图表征、自车动作或轨迹条件。 |
| [**GenieDrive**: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html) <!-- paper:genie-drive --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/mr-d-self-driving/geniedrive?style=flat-square&logo=github&label=Stars)](https://github.com/mr-d-self-driving/geniedrive) | 先预测动作条件下的 4D 占据，再用它约束多视角驾驶视频生成。 |
| [Kinematics-Aware Latent World Models for Data-Efficient Autonomous Driving](https://arxiv.org/abs/2603.07264) <!-- paper:arxiv-2603-07264 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习、潜空间表征。 |
| [Toward Physically Consistent Driving Video World Models under Challenging Trajectories](https://arxiv.org/abs/2603.24506) <!-- paper:arxiv-2603-24506 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wm-research.github.io/PhyGenesis/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及反事实场景。 |
| [Vehicle Dynamics Embedded World Models for Autonomous Driving](https://doi.org/10.1109/tits.2025.3629083) <!-- paper:arxiv-2512-02417 --> | IEEE T-ITS 2026 | — | 论文学习驾驶环境的状态及其演化规律。 |
<!-- topic-world-model-physics-aware:end -->

<!-- topic-world-model-model-based-rl:start -->

<a name="topic-world-model-model-based-rl"></a>

### Model-Based Reinforcement Learning

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**CoIRL-AD**: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving](https://proceedings.mlr.press/v306/zheng26z.html) <!-- paper:arxiv-2510-12560 --> | ICML 2026 | [![GitHub stars](https://img.shields.io/github/stars/SEU-zxj/CoIRL-AD?style=flat-square&logo=github&label=Stars)](https://github.com/SEU-zxj/CoIRL-AD) | 论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、模仿学习。 |
| [Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving](https://arxiv.org/abs/2605.21139) <!-- paper:arxiv-2605-21139 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wuyang98.github.io/CoPhy/) | 论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、鸟瞰图表征。 |
| [**DreamerAD**: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving](https://arxiv.org/abs/2603.24587) <!-- paper:arxiv-2603-24587 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习、自回归预测。 |
| [Residual-Guided Lightweight Reinforcement Learning for Risk-Aware Trajectory Selection with a Frozen World Model](https://arxiv.org/abs/2611.22998) <!-- paper:arxiv-2611-22998 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习。 |
| [**AD-R1**: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving with Impartial World Models](https://arxiv.org/abs/2511.20325) <!-- paper:arxiv-2511-20325 --> | arXiv 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、反事实场景。 |
| [**AdaWM**: Adaptive World Model based Planning for Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d4c745dcbaf8ef0d7e145754e31b1516-Abstract-Conference.html) <!-- paper:arxiv-2501-13072 --> | ICLR 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、潜空间表征。 |
| [**Raw2Drive**: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c2915bc5961edb04e209a524ec167522-Abstract-Conference.html) <!-- paper:arxiv-2505-16394 --> | NeurIPS 2025 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、模仿学习。 |
| [**VLM-SAFE**: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving](https://arxiv.org/abs/2505.16377) <!-- paper:arxiv-2505-16377 --> | arXiv 2025 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及视觉语言建模。 |
| [**WorldRFT**: Latent World Model Planning with Reinforcement Fine-Tuning for Autonomous Driving](https://arxiv.org/abs/2512.19133) <!-- paper:arxiv-2512-19133 --> | arXiv 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、层级或多尺度建模。 |
| [**Think2Drive**: Efficient Reinforcement Learning by Thinking with Latent World Model for Autonomous Driving (in CARLA-v2)](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6129_ECCV_2024_paper.php) <!-- paper:think2drive --> | ECCV 2024 | — | 在 CARLA 中用潜空间世界模型作为神经模拟器，通过基于模型的强化学习训练规划器。 |
| [Recurrent World Models Facilitate Policy Evolution (**RWM**)](https://proceedings.neurips.cc/paper_files/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) <!-- paper:world-models --> | NeurIPS 2018 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://worldmodels.github.io/) | 用生成模型学习强化学习环境的压缩时空表示，并用表示训练小型控制策略。 |
<!-- topic-world-model-model-based-rl:end -->

<!-- topic-world-model-planning-with-world-models:start -->

<a name="topic-world-model-planning-with-world-models"></a>

### World Models for Planning

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**GraphWorld**: Long-Horizon Planning with World Models for End-to-End Autonomous Driving](https://arxiv.org/abs/2606.16274) <!-- paper:arxiv-2606-16274 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及注意力或 Transformer。 |
| [Latent Chain-of-Thought World Modeling for End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Tan_Latent_Chain-of-Thought_World_Modeling_for_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:latent-cot-drive --> | CVPR 2026 | — | 把候选驾驶动作的后果表示为潜空间推理步骤，通过世界模型想象未来并辅助选择动作。 |
| [**PLAN-S**: Bridging Planning with Latent Style Dynamics for Autonomous Driving World Models](https://arxiv.org/abs/2606.06014) <!-- paper:arxiv-2606-06014 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。 |
| [**SAFER**: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving](https://arxiv.org/abs/2611.20107) <!-- paper:arxiv-2611-20107 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://ys-qu.github.io/safer-website/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。 |
| [**UniDrive-WM**: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://eccv.ecva.net/virtual/2026/poster/4081) <!-- paper:unidrive-wm --> | ECCV 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://unidrive-wm.github.io/UniDrive-WM/) | 在同一视觉语言模型中联合训练场景理解、轨迹规划和轨迹条件的未来图像生成。 |
| [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) <!-- paper:drive-occworld --> | AAAI 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drive-occworld.github.io/) | 用历史 BEV 特征和动作条件预测未来占据及占据流，并通过占据代价为候选轨迹评分。 |
| [**DrivingGPT**: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_DrivingGPT_Unifying_Driving_World_Modeling_and_Planning_with_Multi-modal_Autoregressive_ICCV_2025_paper.html) <!-- paper:arxiv-2412-18607 --> | ICCV 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://rogerchern.github.io/DrivingGPT/) | DrivingGPT 用一个多模态自回归 Transformer 同时建模驾驶视觉序列和动作，将未来场景预测与轨迹规划放在同一生成框架中。 |
| [Vision-Centric 4D Occupancy Forecasting and Planning via Implicit Residual World Models](https://arxiv.org/abs/2510.16729) <!-- paper:arxiv-2510-16729 --> | arXiv 2025 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及鸟瞰图表征、时空占据表示。 |
| [**World4Drive**: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_World4Drive_End-to-End_Autonomous_Driving_via_Intention-aware_Physical_Latent_World_Model_ICCV_2025_paper.html) <!-- paper:world4drive --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/ucaszyp/World4Drive?style=flat-square&logo=github&label=Stars)](https://github.com/ucaszyp/World4Drive) | 用视觉基础模型构造含空间与语义信息的潜状态，并根据驾驶意图预测不同候选轨迹对应的未来。 |
| [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving (**Drive-WM**)](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) <!-- paper:drive-wm --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/BraveGroup/Drive-WM?style=flat-square&logo=github&label=Stars)](https://github.com/BraveGroup/Drive-WM) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drive-wm.github.io/) | 用联合时空建模生成可控的多视角驾驶视频。 |
| [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) <!-- paper:arxiv-2406-10714 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://arunbalajeev.github.io/world_models_planning/world_model_paper.html) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及多智能体交互。 |
<!-- topic-world-model-planning-with-world-models:end -->

<!-- topic-world-model-action-conditioned:start -->

<a name="topic-world-model-action-conditioned"></a>

### Action-Conditioned World Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**ActWorld-JEPA**: Action-Conditioned JEPA World Models Meet Latent Planning for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.16579) <!-- paper:arxiv-2611-16579 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/adept-thu/ActWorld-JEPA?style=flat-square&logo=github&label=Stars)](https://github.com/adept-thu/ActWorld-JEPA) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://adept-thu.github.io/ActWorld-JEPA/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征、注意力或 Transformer。 |
| [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) <!-- paper:arxiv-2611-24840 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/binayksingh/does-action-matter?style=flat-square&logo=github&label=Stars)](https://github.com/binayksingh/does-action-matter) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自车动作或轨迹条件。 |
| [**ACT-Bench**: Towards Action Controllable World Models for Autonomous Driving](https://arxiv.org/abs/2412.05337) <!-- paper:arxiv-2412-05337 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/turingmotors/ACT-Bench?style=flat-square&logo=github&label=Stars)](https://github.com/turingmotors/ACT-Bench) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://turingmotors.github.io/actbench/) | 论文构建面向驾驶研究的数据集或评测基准。 |
| [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a066fb44f2fe0d36cf740c873b8890-Abstract-Conference.html) <!-- paper:vista --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/Vista?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/Vista) | 利用历史潜特征保持较长预测的一致性，并用指令、轨迹或速度条件生成可控驾驶视频。 |
<!-- topic-world-model-action-conditioned:end -->

<!-- topic-world-model-bev-and-occupancy:start -->

<a name="topic-world-model-bev-and-occupancy"></a>

### BEV and Occupancy World Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**CascadeOcc**: Rethinking 3D Occupancy World Models with Cascaded VQ Representations](https://arxiv.org/abs/2606.27644) <!-- paper:arxiv-2606-27644 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及大语言模型、自回归预测、时空占据表示。 |
| [Do Occupancy World Models Really Follow Actions?](https://arxiv.org/abs/2611.32029) <!-- paper:arxiv-2611-32029 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及注意力或 Transformer。 |
| [**DrivePI**: Spatial-aware 4D MLLM for Unified Autonomous Driving Understanding, Perception, Prediction and Planning](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_DrivePI_Spatial-aware_4D_MLLM_for_Unified_Autonomous_Driving_Understanding_Perception_CVPR_2026_paper.html) <!-- paper:arxiv-2512-12799 --> | CVPR 2026 | — | 论文研究驾驶场景的未来空间状态建模，主要方法是基于时变占据的预测或生成模型。 |
| [**GeoTex**: Geometry-as-Texture Encoding and History-Grounded 4D Occupancy Forecasting](https://arxiv.org/abs/2611.33693) <!-- paper:arxiv-2611-33693 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示。 |
| [**InfraWorld**: Motion-Aware World Modeling for Roadside 4D Occupancy Forecasting](https://arxiv.org/abs/2610.14544) <!-- paper:arxiv-2610-14544 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及鸟瞰图表征、时空占据表示。 |
| [**MemAnchorWorld**: A Sparse World Model with Horizon-Conditioned Memory Retrieval for Autonomous Driving](https://arxiv.org/abs/2611.32745) <!-- paper:arxiv-2611-32745 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://memanchorworld.github.io/) | MemAnchorWorld 针对长时 4D 占据预测中历史线索容易丢失的问题，按预测时刻分层检索查询与点级记忆锚。 |
| [**OccWAM**: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching](https://arxiv.org/abs/2610.17688) <!-- paper:arxiv-2610-17688 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及流匹配。 |
| [**OWMDrive**: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model](https://arxiv.org/abs/2606.30421) <!-- paper:arxiv-2606-30421 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及扩散模型。 |
| [**ResWorld**: Temporal Residual World Model for End-to-End Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0b6df1a973b82b3cf7fadca6c387ae5a-Abstract-Conference.html) <!-- paper:arxiv-2602-10884 --> | ICLR 2026 | [![GitHub stars](https://img.shields.io/github/stars/mengtan00/ResWorld?style=flat-square&logo=github&label=Stars)](https://github.com/mengtan00/ResWorld.git) | 论文学习驾驶环境的状态及其演化规律，摘要涉及鸟瞰图表征。 |
| [**ShoWorld**: Shape-Faithful Multi-Hypothesis Occupancy World Model](https://arxiv.org/abs/2611.24457) <!-- paper:arxiv-2611-24457 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化。 |
| [**UniCORN**: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving](https://arxiv.org/abs/2612.05416) <!-- paper:arxiv-2612-05416 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://metarobo.github.io/UniCORN/) | UniCORN 将时序几何表示与文本语义对齐到同一潜空间，让一个视觉语言模型同时完成 4D 占据预测和场景推理。 |
| [**VISA**: VLM-Guided Instance Semantic Auditing for 3D Occupancy World Models](https://arxiv.org/abs/2606.13460) <!-- paper:arxiv-2606-13460 --> | arXiv 2026 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及视觉语言建模。 |
| [**I²-World**: Intra-Inter Tokenization for Efficient Dynamic 4D Scene Forecasting](https://arxiv.org/abs/2507.09144) <!-- paper:arxiv-2507-09144 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/lzzzzzm/II-World?style=flat-square&logo=github&label=Stars)](https://github.com/lzzzzzm/II-World) | 论文学习驾驶环境的状态及其演化规律，摘要涉及时空占据表示。 |
| [Aligned Delta-Triplane Transformers as Occupancy World Models](https://arxiv.org/abs/2503.07338) <!-- paper:arxiv-2503-07338 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/kyoran/ADTT?style=flat-square&logo=github&label=Stars)](https://github.com/kyoran/ADTT) | 论文建模道路环境的三维占据及其时序变化，摘要涉及自车动作或轨迹条件、注意力或 Transformer。 |
| [**DiVE**: Efficient Multi-View Driving Scenes Generation Based on Video Diffusion Transformer](https://arxiv.org/abs/2504.19614) <!-- paper:arxiv-2504-19614 --> | arXiv 2025 | — | DiVE 使用鸟瞰布局与文字条件驱动多视角视频扩散。 |
| [**DynamicCity**: Large-Scale 4D Occupancy Generation from Dynamic Scenes](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6506964d22ede4d36adae956e6a9919a-Abstract-Conference.html) <!-- paper:arxiv-2410-18084 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/3DTopia/DynamicCity?style=flat-square&logo=github&label=Stars)](https://github.com/3DTopia/DynamicCity) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://dynamic-city.github.io/) | 论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示。 |
| [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://openaccess.thecvf.com/content/ICCV2025/html/Li_End-to-End_Driving_with_Online_Trajectory_Evaluation_via_BEV_World_Model_ICCV_2025_paper.html) <!-- paper:arxiv-2504-01941 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/liyingyanUCAS/WoTE?style=flat-square&logo=github&label=Stars)](https://github.com/liyingyanUCAS/WoTE) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。 |
| [**GaussianWorld**: Gaussian World Model for Streaming 3D Occupancy Prediction](https://openaccess.thecvf.com/content/CVPR2025/html/Zuo_GaussianWorld_Gaussian_World_Model_for_Streaming_3D_Occupancy_Prediction_CVPR_2025_paper.html) <!-- paper:arxiv-2412-10373 --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/zuosc19/GaussianWorld?style=flat-square&logo=github&label=Stars)](https://github.com/zuosc19/GaussianWorld) | 论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示、自车动作或轨迹条件。 |
| [**OccProphet**: Pushing Efficiency Frontier of Camera-Only 4D Occupancy Forecasting with Observer-Forecaster-Refiner Framework](https://arxiv.org/abs/2502.15180) <!-- paper:arxiv-2502-15180 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/JLChen-C/OccProphet?style=flat-square&logo=github&label=Stars)](https://github.com/JLChen-C/OccProphet) | 论文建模道路环境的三维占据及其时序变化，摘要涉及时空建模。 |
| [**OmniGen**: Unified Multimodal Sensor Generation for Autonomous Driving](https://arxiv.org/abs/2512.14225) <!-- paper:arxiv-2512-14225 --> | arXiv 2025 | — | 论文建模驾驶场景的三维传感观测，摘要涉及鸟瞰图表征。 |
| [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9c979c7a7bcc6a791c3b492697f97e1e-Abstract-Conference.html) <!-- paper:arxiv-2502-07309 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/getterupper/PreWorld?style=flat-square&logo=github&label=Stars)](https://github.com/getterupper/PreWorld) | 论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示、自监督或无监督学习。 |
| [**SparseWorld-TC**: Trajectory-Conditioned Sparse Occupancy World Model](https://arxiv.org/abs/2511.22039) <!-- paper:arxiv-2511-22039 --> | arXiv 2025 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及离散标记化、鸟瞰图表征。 |
| [**SparseWorld**: A Flexible, Adaptive, and Efficient 4D Occupancy World Model Powered by Sparse and Dynamic Queries](https://arxiv.org/abs/2510.17482) <!-- paper:arxiv-2510-17482 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/MSunDYY/SparseWorld?style=flat-square&logo=github&label=Stars)](https://github.com/MSunDYY/SparseWorld) | 论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示。 |
| [**UniScene**: Unified Occupancy-centric Driving Scene Generation](https://openaccess.thecvf.com/content/CVPR2025/html/Li_UniScene_Unified_Occupancy-centric_Driving_Scene_Generation_CVPR_2025_paper.html) <!-- paper:arxiv-2412-05435 --> | CVPR 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://arlo0o.github.io/uniscene/) | UniScene 把语义占据用作共享的三维中间表示，统一生成占据序列、相机视频与 LiDAR 点云，用于构建具有多种标注的驾驶场景。 |
| [An Efficient Occupancy World Model via Decoupled Dynamic Flow and Image-assisted Training](https://arxiv.org/abs/2412.13772) <!-- paper:arxiv-2412-13772 --> | arXiv 2024 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及点云表示、时空占据表示。 |
| [**BEVWorld**: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) <!-- paper:arxiv-2407-05679 --> | arXiv 2024 | — | BEVWorld 将相机与 LiDAR 观测编码到共享鸟瞰潜空间，再用时序扩散模型生成未来场景，以支持多种传感模态的联合预测。 |
| [**CarFormer**: Self-Driving with Learned Object-Centric Representations](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/753_ECCV_2024_paper.php) <!-- paper:arxiv-2407-15843 --> | ECCV 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://kuis-ai.github.io/CarFormer/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。 |
| [**DOME**: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) <!-- paper:arxiv-2410-10429 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://gusongen.github.io/DOME) | 论文建模道路环境的三维占据及其时序变化，摘要涉及扩散模型、时空占据表示。 |
| [**DriveWorld**: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Min_DriveWorld_4D_Pre-trained_Scene_Understanding_via_World_Models_for_Autonomous_CVPR_2024_paper.html) <!-- paper:arxiv-2405-04390 --> | CVPR 2024 | — | DriveWorld 从多相机驾驶视频预训练四维场景表示。 |
| [**OccLLaMA**: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) <!-- paper:arxiv-2409-03272 --> | arXiv 2024 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、自回归预测。 |
| [**OccSora**: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) <!-- paper:occsora --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/wzzheng/OccSora?style=flat-square&logo=github&label=Stars)](https://github.com/wzzheng/OccSora) | 对动态 3D 占据序列进行时空标记化，再用轨迹条件的扩散 Transformer 生成 4D 占据。 |
| [**OccWorld**: Learning a 3D Occupancy World Model for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) <!-- paper:occworld --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/wzzheng/OccWorld?style=flat-square&logo=github&label=Stars)](https://github.com/wzzheng/OccWorld) | 将 3D 占据编码为离散场景标记，利用时空生成 Transformer 联合预测未来占据和自车轨迹。 |
| [Panacea: Panoramic and Controllable Video Generation for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Wen_Panacea_Panoramic_and_Controllable_Video_Generation_for_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2311-16813 --> | CVPR 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://panacea-ad.github.io/) | Panacea 用鸟瞰布局作为条件生成环视驾驶视频，结合四维注意力、多阶段生成与 ControlNet 保持视角和时间上的一致性。 |
| [**RenderWorld**: World Model with Self-Supervised 3D Label](https://arxiv.org/abs/2409.11356) <!-- paper:arxiv-2409-11356 --> | arXiv 2024 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。 |
| [**UnO**: Unsupervised Occupancy Fields for Perception and Forecasting](https://arxiv.org/abs/2406.08691) <!-- paper:arxiv-2406-08691 --> | arXiv 2024 | — | 论文建模道路环境的三维占据及其时序变化，摘要涉及鸟瞰图表征。 |
| [**WoVoGen**: World Volume-aware Diffusion for Controllable Multi-camera Driving Scene Generation](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10410_ECCV_2024_paper.php) <!-- paper:wovogen --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/LogosIntelligenceLab/WoVoGen?style=flat-square&logo=github&label=Stars)](https://github.com/LogosIntelligenceLab/WoVoGen) | 先根据自车控制序列预测随时间演化的世界体积，再据此生成相互一致的多相机视频。 |
| [**OccNeRF**: Advancing 3D Occupancy Prediction in LiDAR-Free Environments](https://arxiv.org/abs/2312.09243) <!-- paper:arxiv-2312-09243 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/LinShan-Bin/OccNeRF?style=flat-square&logo=github&label=Stars)](https://github.com/LinShan-Bin/OccNeRF) | 论文建模道路环境的三维占据及其时序变化，摘要涉及自监督或无监督学习。 |
| [**UniWorld**: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) <!-- paper:arxiv-2308-07234 --> | arXiv 2023 | — | 论文建模驾驶场景的三维传感观测，摘要涉及时空占据表示。 |
<!-- topic-world-model-bev-and-occupancy:end -->

<!-- topic-world-model-three-and-four-dimensional:start -->

<a name="topic-world-model-three-and-four-dimensional"></a>

### 3D and 4D World Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update](https://arxiv.org/abs/2610.07031) <!-- paper:arxiv-2610-07031 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://liujiuming123.github.io/Artemis/) | 论文对交通参与者及其交互过程进行建模，摘要涉及多智能体交互。 |
| [Beyond the Camera: A Tri-Modal Driving World Model for Future RGB, Thermal, and LiDAR Forecasting in Adverse Weather](https://arxiv.org/abs/2611.22669) <!-- paper:arxiv-2611-22669 --> | arXiv 2026 | — | 论文建模驾驶场景的三维传感观测。 |
| [**Drive2Gauss**: FeedForward 4D Gaussian Reconstruction from Multimodal Generative Driving Videos](https://arxiv.org/abs/2610.26585) <!-- paper:arxiv-2610-26585 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://zttt04.github.io/Drive2Gauss_page/) | 论文对道路场景的视觉演化进行生成或预测。 |
| [**DriveRender**: Geometry-Grounded Autoregressive Generative Rendering for Driving Scenes](https://arxiv.org/abs/2611.40556) <!-- paper:arxiv-2611-40556 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://xujiayi777.github.io/DriveRender/) | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及扩散模型、高斯溅射、自回归预测。 |
| [DriveWorld3D Evidence Constrained 3D World Modeling and Generative Simulation for Real-World Autonomous Driving](https://arxiv.org/abs/2610.22450) <!-- paper:arxiv-2610-22450 --> | arXiv 2026 | — | 论文搭建或改进自动驾驶仿真流程，摘要涉及高斯溅射、神经辐射场、自车动作或轨迹条件。 |
| [**GaussianDWM++**: Language-Grounded 3D Gaussian Driving World Model for Unified Scene Understanding, Editing, and Multi-Modal Generation](https://arxiv.org/abs/2608.16234) <!-- paper:arxiv-2608-16234 --> | arXiv 2026 | — | GaussianDWM++ 将视觉语言基础模型的特征蒸馏到三维高斯图元，对齐高斯世界标记与图像表征，用同一表示支持场景理解、语言推理、可控四维编辑和多模态生成。 |
| [**GaussianDWM**: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_GaussianDWM_3D_Gaussian_Driving_World_Model_for_Unified_Scene_Understanding_CVPR_2026_paper.html) <!-- paper:arxiv-2512-23180 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/dtc111111/GaussianDWM?style=flat-square&logo=github&label=Stars)](https://github.com/dtc111111/GaussianDWM) | 论文建模驾驶场景的三维传感观测，摘要涉及视觉语言建模、大语言模型。 |
| [**HERMES++**: Toward a Unified Driving World Model for 3D Scene Understanding and Generation](https://arxiv.org/abs/2604.28196) <!-- paper:arxiv-2604-28196 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://h-embodvis.github.io/HERMESV2/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及大语言模型。 |
| [Interpreting Driving World Models with Spatial Block-Sparse Features](https://arxiv.org/abs/2611.41523) <!-- paper:arxiv-2611-41523 --> | arXiv 2026 | — | 论文重建驾驶场景并支持视角变化下的渲染。 |
| [**LiSTAR**: Ray-Centric World Models for 4D LiDAR Sequences in Autonomous Driving](https://eccv.ecva.net/virtual/2026/poster/5672) <!-- paper:arxiv-2511-16049 --> | ECCV 2026 | [![GitHub stars](https://img.shields.io/github/stars/ocean-luna/LiSTAR?style=flat-square&logo=github&label=Stars)](https://github.com/ocean-luna/LiSTAR) | 论文建模驾驶场景的三维传感观测，摘要涉及点云表示。 |
| [**MagicDrive3D**: Controllable 3D Generation for Any-View Rendering in Street Scenes](https://openaccess.thecvf.com/content/WACV2026/html/Gao_MagicDrive3D_Controllable_3D_Generation_for_Any-View_Rendering_in_Street_Scenes_WACV_2026_paper.html) <!-- paper:arxiv-2405-14475 --> | WACV 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://flymin.github.io/magicdrive3d) | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及高斯溅射。 |
| [One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding](https://arxiv.org/abs/2611.30007) <!-- paper:arxiv-2611-30007 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://minwoo0611.github.io/OneLatentWorld) | 论文学习驾驶环境的状态及其演化规律，摘要涉及扩散 Transformer、点云表示、注意力或 Transformer。 |
| [**PanDWM**: Panoramic 4D Driving World Models](https://arxiv.org/abs/2611.19857) <!-- paper:arxiv-2611-19857 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://aigeeksgroup.github.io/PanDWM/) | 论文对道路场景的视觉演化进行生成或预测。 |
| [**RadarGen**: Automotive Radar Point Cloud Generation from Cameras](https://eccv.ecva.net/virtual/2026/poster/4188) <!-- paper:arxiv-2512-17897 --> | ECCV 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://radargen.github.io/) | 论文建模驾驶场景的三维传感观测，摘要涉及扩散模型、点云表示。 |
| [**U4D**: Uncertainty-Aware 4D World Modeling from LiDAR Sequences](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_U4D_Uncertainty-Aware_4D_World_Modeling_from_LiDAR_Sequences_CVPR_2026_paper.html) <!-- paper:arxiv-2512-02982 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/worldbench/U4D?style=flat-square&logo=github&label=Stars)](https://github.com/worldbench/U4D) | 论文建模驾驶场景的三维传感观测，摘要涉及点云表示、时空建模。 |
| [**URL-Sim**: Unified and Regulated LiDAR Simulation for High-Fidelity Reconstruction of Dynamic Driving Scenes](https://arxiv.org/abs/2611.12932) <!-- paper:arxiv-2611-12932 --> | arXiv 2026 | — | 论文建模驾驶场景的三维传感观测，摘要涉及高斯溅射、神经辐射场。 |
| [**WorldSplat**: Gaussian-Centric Feed-Forward 4D Scene Generation for Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6fa4a1def9d60b5bf6078e13c900c45c-Abstract-Conference.html) <!-- paper:arxiv-2509-23402 --> | ICLR 2026 | [![GitHub stars](https://img.shields.io/github/stars/xiaomi-research/worldsplat?style=flat-square&logo=github&label=Stars)](https://github.com/xiaomi-research/worldsplat) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、高斯溅射。 |
| [Xiaomi Auto World Model: A Joint World Model Integrating Reconstruction and Generation for Autonomous Driving](https://arxiv.org/abs/2605.18137) <!-- paper:arxiv-2605-18137 --> | arXiv 2026 | — | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及跨视角一致性建模。 |
| [4D Driving Scene Generation With Stereo Forcing](https://arxiv.org/abs/2509.20251) <!-- paper:arxiv-2509-20251 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://jiangxb98.github.io/PhiGensis/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、高斯溅射。 |
| [**CoGen**: 3D Consistent Video Generation via Adaptive Conditioning for Autonomous Driving](https://arxiv.org/abs/2503.22231) <!-- paper:arxiv-2503-22231 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及道路地图或三维布局。 |
| [**DiST-4D**: Disentangled Spatiotemporal Diffusion with Metric Depth for 4D Driving Scene Generation](https://arxiv.org/abs/2503.15208) <!-- paper:arxiv-2503-15208 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://royalmelon0505.github.io/DiST-4D/) | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及扩散模型。 |
| [**DriveDreamer4D**: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_DriveDreamer4D_World_Models_Are_Effective_Data_Machines_for_4D_Driving_CVPR_2025_paper.html) <!-- paper:drivedreamer4d --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/GigaAI-research/DriveDreamer4D?style=flat-square&logo=github&label=Stars)](https://github.com/GigaAI-research/DriveDreamer4D) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivedreamer4d.github.io/) | 用驾驶世界模型合成新轨迹的视频，将真实与合成数据联合用于 4D 高斯优化。 |
| [**GeoDrive**: 3D Geometry-Informed Driving World Model with Precise Action Control](https://arxiv.org/abs/2505.22421) <!-- paper:arxiv-2505-22421 --> | arXiv 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**HERMES**: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_HERMES_A_Unified_Self-Driving_World_Model_for_Simultaneous_3D_Scene_ICCV_2025_paper.html) <!-- paper:arxiv-2501-14729 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/LMD0311/HERMES?style=flat-square&logo=github&label=Stars)](https://github.com/LMD0311/HERMES) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lmd0311.github.io/HERMES/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及大语言模型、鸟瞰图表征。 |
| [Learning to Generate 4D LiDAR Sequences](https://arxiv.org/abs/2509.11959) <!-- paper:arxiv-2509-11959 --> | arXiv 2025 | — | 论文建模驾驶场景的三维传感观测，摘要涉及点云表示。 |
| [**LiDARCrafter**: Dynamic 4D World Modeling from LiDAR Sequences](https://arxiv.org/abs/2508.03692) <!-- paper:arxiv-2508-03692 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lidarcrafter.github.io/) | 论文建模驾驶场景的三维传感观测，摘要涉及自回归预测、点云表示、时空占据表示。 |
| [**LSD-3D**: Large-Scale 3D Driving Scene Generation with Geometry Grounding](https://arxiv.org/abs/2508.19204) <!-- paper:arxiv-2508-19204 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://princeton-computational-imaging.github.io/LSD-3D/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型。 |
| [**OpenTwinMap**: An Open-Source Digital Twin Generator for Urban Autonomous Driving](https://arxiv.org/abs/2511.21925) <!-- paper:arxiv-2511-21925 --> | arXiv 2025 | — | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及点云表示。 |
| [Realistic and Controllable 3D Gaussian-Guided Object Editing for Driving Video Generation](https://arxiv.org/abs/2508.20471) <!-- paper:arxiv-2508-20471 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及高斯溅射、层级或多尺度建模。 |
| [**ReconDreamer**: Crafting World Models for Driving Scene Reconstruction via Online Restoration](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_ReconDreamer_Crafting_World_Models_for_Driving_Scene_Reconstruction_via_Online_CVPR_2025_paper.html) <!-- paper:arxiv-2411-19548 --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/GigaAI-research/ReconDreamer?style=flat-square&logo=github&label=Stars)](https://github.com/GigaAI-research/ReconDreamer) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://recondreamer.github.io) | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及高斯溅射、神经辐射场。 |
| [**UniFuture**: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) <!-- paper:arxiv-2503-13587 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/dk-liang/UniFuture?style=flat-square&logo=github&label=Stars)](https://github.com/dk-liang/UniFuture) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://dk-liang.github.io/UniFuture/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征、时空建模、层级或多尺度建模。 |
| [**DrivingGaussian**: Composite Gaussian Splatting for Surrounding Dynamic Autonomous Driving Scenes](https://openaccess.thecvf.com/content/CVPR2024/html/Zhou_DrivingGaussian_Composite_Gaussian_Splatting_for_Surrounding_Dynamic_Autonomous_Driving_Scenes_CVPR_2024_paper.html) <!-- paper:arxiv-2312-07920 --> | CVPR 2024 | — | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及高斯溅射。 |
| [**HoloDrive**: Holistic 2D-3D Multi-Modal Street Scene Generation for Autonomous Driving](https://arxiv.org/abs/2412.01407) <!-- paper:arxiv-2412-01407 --> | arXiv 2024 | — | 论文建模驾驶场景的三维传感观测，摘要涉及点云表示。 |
| [**InfiniCube**: Unbounded and Controllable Dynamic 3D Driving Scene Generation with World-Guided Video Models](https://arxiv.org/abs/2412.03934) <!-- paper:arxiv-2412-03934 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.nvidia.com/labs/toronto-ai/infinicube/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及道路地图或三维布局。 |
| [**LidarDM**: Generative LiDAR Simulation in a Generated World](https://arxiv.org/abs/2404.02903) <!-- paper:arxiv-2404-02903 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/vzyrianov/lidardm?style=flat-square&logo=github&label=Stars)](https://github.com/vzyrianov/lidardm) | 论文建模驾驶场景的三维传感观测，摘要涉及点云表示。 |
| [**MagicDrive**: Street View Generation with Diverse 3D Geometry Control](https://proceedings.iclr.cc/paper_files/paper/2024/hash/635351dc3d18116d1a44ca31592e2f9a-Abstract-Conference.html) <!-- paper:magicdrive --> | ICLR 2024 | [![GitHub stars](https://img.shields.io/github/stars/cure-lab/MagicDrive?style=flat-square&logo=github&label=Stars)](https://github.com/cure-lab/MagicDrive) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://gaoruiyuan.com/magicdrive/) | 融合相机位姿、道路地图、3D 框与文本来控制街景合成，并用跨视角注意力保持多相机输出一致。 |
| [**NeuRAD**: Neural Rendering for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Tonderski_NeuRAD_Neural_Rendering_for_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2311-15260 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/georghess/neurad-studio?style=flat-square&logo=github&label=Stars)](https://github.com/georghess/neurad-studio) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.zenseact.com/publications/neurad/) | 面向驾驶回放与仿真，利用神经渲染重建车辆和街景，支持摄像头与激光雷达传感器数据生成。 |
| [Neural Rendering based Urban Scene Reconstruction for Autonomous Driving](https://arxiv.org/abs/2402.06826) <!-- paper:arxiv-2402-06826 --> | arXiv 2024 | — | 论文重建驾驶场景并支持视角变化下的渲染。 |
| [Street Gaussians: Modeling Dynamic Urban Scenes with Gaussian Splatting](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/9243_ECCV_2024_paper.php) <!-- paper:arxiv-2401-01339 --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/zju3dv/street_gaussians?style=flat-square&logo=github&label=Stars)](https://github.com/zju3dv/street_gaussians) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://zju3dv.github.io/street_gaussians/) | 论文重建驾驶场景并支持视角变化下的渲染，摘要涉及神经辐射场、点云表示。 |
| [**TCLC-GS**: Tightly Coupled LiDAR-Camera Gaussian Splatting for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7983_ECCV_2024_paper.php) <!-- paper:arxiv-2404-02410 --> | ECCV 2024 | — | 论文建模驾驶场景的三维传感观测，摘要涉及高斯溅射。 |
| [Visual Point Cloud Forecasting enables Scalable Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Visual_Point_Cloud_Forecasting_enables_Scalable_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2312-17655 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/ViDAR?style=flat-square&logo=github&label=Stars)](https://github.com/OpenDriveLab/ViDAR) | 论文建模驾驶场景的三维传感观测，摘要涉及点云表示。 |
<!-- topic-world-model-three-and-four-dimensional:end -->

<!-- topic-world-model-video-generation:start -->

<a name="topic-world-model-video-generation"></a>

### Video Generation World Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**Adaptive-WAM**: Quality-Guided Early-Exit Planning from Intermediate Video-Diffusion Features](https://arxiv.org/abs/2608.06008) <!-- paper:arxiv-2608-06008 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、扩散模型、注意力或 Transformer。 |
| [**BadDreamer**: Transferable Backdoor Attacks against Video World Models for Autonomous Driving](https://arxiv.org/abs/2606.21172) <!-- paper:arxiv-2606-21172 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及时空建模。 |
| [Boosting Driving World Models with LiDAR Supervision](https://arxiv.org/abs/2612.17126) <!-- paper:arxiv-2612-17126 --> | arXiv 2026 | — | 论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。 |
| [**BoschDreams-7V**: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving](https://arxiv.org/abs/2611.36334) <!-- paper:arxiv-2611-36334 --> | arXiv 2026 | — | BoschDreams-7V 将交通状态演化与图像合成分开，先用显式 3D 仿真推进交通并向各相机投影地图与目标框，再由因果扩散 Transformer 合成七路视频。 |
| [Breaking survivorship bias in driving world models](https://arxiv.org/abs/2611.11516) <!-- paper:arxiv-2611-11516 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://zihaosheng.github.io/NWM/) | 论文对道路场景的视觉演化进行生成或预测。 |
| [**CausalDrive**: Real-time Causal World Models for Autonomous Driving](https://eccv.ecva.net/virtual/2026/poster/3753) <!-- paper:arxiv-2606-15341 --> | ECCV 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及自回归预测。 |
| [**CoDrive**: Cross-Vehicle World-Consistent Video Generation with Precise Trajectory Control for Cooperative Driving](https://arxiv.org/abs/2609.34749) <!-- paper:arxiv-2609-34749 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及多智能体交互。 |
| [**DeepSight**: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://proceedings.mlr.press/v306/zhang26gq.html) <!-- paper:paper-7c5e6131885b --> | ICML 2026 | — | 论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。 |
| [**DriveForge**: An Open Foundation for Multi-Camera Driving Video Synthesis and Real-Time Simulation](https://arxiv.org/abs/2612.03708) <!-- paper:arxiv-2612-03708 --> | arXiv 2026 | — | 论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。 |
| [**DriveLaW**: Unifying Planning and Video Generation in a Latent Driving World](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_DriveLaW_Unifying_Planning_and_Video_Generation_in_a_Latent_Driving_CVPR_2026_paper.html) <!-- paper:paper-52c10eb0191f --> | CVPR 2026 | — | 论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。 |
| [**DriveOddsBench**: Are Driving Video World Models Aligned with Real-World Odds?](https://arxiv.org/abs/2611.29275) <!-- paper:arxiv-2611-29275 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/hhjj233/DriveOddsBench?style=flat-square&logo=github&label=Stars)](https://github.com/hhjj233/DriveOddsBench) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://hhjj233.github.io/DriveOddsBench-page/) | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及自车动作或轨迹条件。 |
| [**DriveReferee**: Geometric Safety Verdicts Need Not Be Learned for Driving World-Action Models](https://arxiv.org/abs/2609.22762) <!-- paper:arxiv-2609-22762 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**FAR-Drive**: Frame-AutoRegressive Video Generation for Autonomous Driving](https://arxiv.org/abs/2603.14938) <!-- paper:arxiv-2603-14938 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、自回归预测、注意力或 Transformer。 |
| [**ForgeDrive**: Bidirectional Cross-Conditioning for Unified Visual-Action Generation in Autonomous Driving](https://arxiv.org/abs/2606.31226) <!-- paper:arxiv-2606-31226 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、自回归预测。 |
| [**GenLPO**: Generation-Informed Local Preference Optimization for Driving World Models](https://arxiv.org/abs/2611.38965) <!-- paper:arxiv-2611-38965 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**GenOne**: Generate Once, Render Multiple Views for Multi-Camera Driving Video Generation](https://arxiv.org/abs/2611.41524) <!-- paper:arxiv-2611-41524 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lty2226262.github.io/genone/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及跨视角一致性建模。 |
| [**GeoWAM**: Visual Geometry World Action Models for Autonomous Driving](https://arxiv.org/abs/2608.23486) <!-- paper:arxiv-2608-23486 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**GeoWorldAD**: Geometry World Action Model for Autonomous Driving](https://arxiv.org/abs/2607.17521) <!-- paper:arxiv-2607-17521 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及层级或多尺度建模。 |
| [Is Energy Guidance All You Need? Training-Free Norm Injection for Driving World Models](https://arxiv.org/abs/2607.10781) <!-- paper:arxiv-2607-10781 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及反事实场景。 |
| [Learning Agent-Centric Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2611.22880) <!-- paper:arxiv-2611-22880 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://agentworld-ad.github.io/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及视觉语言动作建模、强化学习、潜空间表征。 |
| [**MAD**: Motion Appearance Decoupling for efficient Driving World Models](https://openaccess.thecvf.com/content/CVPR2026/html/Rahimi_MAD_Motion_Appearance_Decoupling_for_efficient_Driving_World_Models_CVPR_2026_paper.html) <!-- paper:arxiv-2601-09452 --> | CVPR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://vita-epfl.github.io/MAD-World-Model/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型。 |
| [Momentum: Persistent Dynamics for Video World Models](https://arxiv.org/abs/2610.23423) <!-- paper:arxiv-2610-23423 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及点云表示。 |
| [**muSync-GS**: Physics-Synchronized Driving Video Synthesis for Weather and Geometric Road Hazards](https://arxiv.org/abs/2608.04412) <!-- paper:arxiv-2608-04412 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**OmniDrive**: An LLM-Choreographed Multi-Agent World Model with Unified Latent Co-Compression for Multi-View Driving Video Generation](https://arxiv.org/abs/2606.17536) <!-- paper:arxiv-2606-17536 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及大语言模型、多智能体交互。 |
| [**ReWorld**: Representation Learning for World Action Models](https://arxiv.org/abs/2606.27504) <!-- paper:arxiv-2606-27504 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及强化学习。 |
| [**ShareVerse**: Multi-Agent Consistent Video Generation for Shared World Modeling](https://arxiv.org/abs/2603.02697) <!-- paper:arxiv-2603-02697 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及多智能体交互、时空建模。 |
| [**SimVTA**: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models](https://arxiv.org/abs/2610.13781) <!-- paper:arxiv-2610-13781 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://opendrivelab.com/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及高斯溅射、强化学习。 |
| [**SWIFT**: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving](https://arxiv.org/abs/2611.23813) <!-- paper:arxiv-2611-23813 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**WA-JEPA**: Rethinking the Video JEPA Paradigm for World-Action Modeling in Autonomous Driving](https://arxiv.org/abs/2608.20974) <!-- paper:arxiv-2608-20974 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/AFARI-Research/WA-JEPA?style=flat-square&logo=github&label=Stars)](https://github.com/AFARI-Research/WA-JEPA) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及流匹配、潜空间表征、自监督或无监督学习。 |
| [**WorldLens**: Full-Spectrum Evaluations of Driving World Models in Real World](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_WorldLens_Full-Spectrum_Evaluations_of_Driving_World_Models_in_Real_World_CVPR_2026_paper.html) <!-- paper:arxiv-2512-10958 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/worldbench/WorldLens?style=flat-square&logo=github&label=Stars)](https://github.com/worldbench/WorldLens) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://worldbench.github.io/worldlens) | 论文对道路场景的视觉演化进行生成或预测。 |
| [**X-World**: Controllable Ego-Centric Multi-Camera World Models for Scalable End-to-End Driving](https://arxiv.org/abs/2603.19979) <!-- paper:arxiv-2603-19979 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及自车动作或轨迹条件。 |
| [**AVD2**: Accident Video Diffusion for Accident Video Description](https://arxiv.org/abs/2502.14801) <!-- paper:arxiv-2502-14801 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://an-answer-tree.github.io/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、自然语言指令。 |
| [**CVD-STORM**: Cross-View Video Diffusion with Spatial-Temporal Reconstruction Model for Autonomous Driving](https://arxiv.org/abs/2510.07944) <!-- paper:arxiv-2510-07944 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://sensetime-fvg.github.io/CVD-STORM) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、跨视角一致性建模、时空建模。 |
| [**DriveX**: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Shi_DriveX_Omni_Scene_Modeling_for_Learning_Generalizable_World_Knowledge_in_ICCV_2025_paper.html) <!-- paper:arxiv-2505-19239 --> | ICCV 2025 | — | 论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。 |
| [**FutureSightDrive**: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61466f2c7a87edfa5898665c70af0e90-Abstract-Conference.html) <!-- paper:arxiv-2505-17685 --> | NeurIPS 2025 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及时空建模。 |
| [**MagicDrive-V2**: High-Resolution Long Video Generation for Autonomous Driving with Adaptive Control](https://openaccess.thecvf.com/content/ICCV2025/html/Gao_MagicDrive-V2_High-Resolution_Long_Video_Generation_for_Autonomous_Driving_with_Adaptive_ICCV_2025_paper.html) <!-- paper:arxiv-2411-13807 --> | ICCV 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://gaoruiyuan.com/magicdrive-v2/) | MagicDrive-V2 采用多视角扩散 Transformer 和时空条件编码生成长视频，可用三维布局与文字控制几何和场景内容。 |
| [**MaskGWM**: A Generalizable Driving World Model with Video Mask Reconstruction](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_MaskGWM_A_Generalizable_Driving_World_Model_with_Video_Mask_Reconstruction_CVPR_2025_paper.html) <!-- paper:arxiv-2502-11663 --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/SenseTime-FVG/OpenDWM?style=flat-square&logo=github&label=Stars)](https://github.com/SenseTime-FVG/OpenDWM) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、扩散模型、跨视角一致性建模。 |
| [**MiLA**: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) <!-- paper:arxiv-2503-15875 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [**MoVieDrive**: Urban Scene Synthesis with Multi-Modal Multi-View Video Diffusion Transformer](https://arxiv.org/abs/2508.14327) <!-- paper:arxiv-2508-14327 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、注意力或 Transformer。 |
| [**OmniNWM**: Omniscient Driving Navigation World Models](https://arxiv.org/abs/2510.18313) <!-- paper:arxiv-2510-18313 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://arlo0o.github.io/OmniNWM/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及自回归预测。 |
| [Orbis: Overcoming Challenges of Long-Horizon Prediction in Driving World Models](https://arxiv.org/abs/2507.13162) <!-- paper:arxiv-2507-13162 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lmb-freiburg.github.io/orbis.github.io/) | Orbis 研究长时驾驶视频预测。 |
| [Other Vehicle Trajectories Are Also Needed: A Driving World Model Unifies Ego-Other Vehicle Trajectories in Video Latent Space](https://arxiv.org/abs/2503.09215) <!-- paper:arxiv-2503-09215 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、鸟瞰图表征、时空建模。 |
| [**ProphetDWM**: A Driving World Model for Rolling Out Future Actions and Videos](https://arxiv.org/abs/2505.18650) <!-- paper:arxiv-2505-18650 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [Seeing Clearly, Forgetting Deeply: Revisiting Fine-Tuned Video Generators for Driving Simulation](https://arxiv.org/abs/2508.16512) <!-- paper:arxiv-2508-16512 --> | arXiv 2025 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [Simulating the Visual World with Artificial Intelligence: A Roadmap](https://arxiv.org/abs/2511.08585) <!-- paper:arxiv-2511-08585 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://world-model-roadmap.github.io/) | 论文对道路场景的视觉演化进行生成或预测。 |
| [**UniMLVG**: Unified Framework for Multi-view Long Video Generation with Comprehensive Control Capabilities for Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_UniMLVG_Unified_Framework_for_Multi-view_Long_Video_Generation_with_Comprehensive_ICCV_2025_paper.html) <!-- paper:arxiv-2412-04842 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/SenseTime-FVG/OpenDWM?style=flat-square&logo=github&label=Stars)](https://github.com/SenseTime-FVG/OpenDWM) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://sensetime-fvg.github.io/UniMLVG/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、跨视角一致性建模。 |
| [VaViM and VaVAM: Autonomous Driving through Video Generative Modeling](https://arxiv.org/abs/2502.15672) <!-- paper:arxiv-2502-15672 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/valeoai/VideoActionModel?style=flat-square&logo=github&label=Stars)](https://github.com/valeoai/VideoActionModel) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://valeoai.github.io/vavim-vavam/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及模仿学习、时空建模。 |
| [**DINO-Foresight**: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) <!-- paper:arxiv-2412-11673 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://dino-foresight.github.io/) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及自监督或无监督学习、注意力或 Transformer。 |
| [**DriveDreamer-2**: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) <!-- paper:drivedreamer-2 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivedreamer2.github.io/) | 用语言模型把用户描述转换为交通参与者轨迹，结合道路拓扑构造受控的多视角视频。 |
| [**DriveDreamer**: Towards Real-world-driven World Models for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6416_ECCV_2024_paper.php) <!-- paper:drivedreamer --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/JeffWang987/DriveDreamer?style=flat-square&logo=github&label=Stars)](https://github.com/JeffWang987/DriveDreamer) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivedreamer.github.io/) | 从真实驾驶场景训练扩散世界模型，先学习结构化交通约束，再学习未来场景演化。 |
| [**DrivingDiffusion**: Layout-Guided Multi-View Driving Scenarios Video Generation with Latent Diffusion Model](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10097_ECCV_2024_paper.php) <!-- paper:drivingdiffusion --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/shalfun/DrivingDiffusion?style=flat-square&logo=github&label=Stars)](https://github.com/shalfun/DrivingDiffusion) | 根据 3D 布局合成多相机驾驶视频，通过多阶段生成和相邻视角信息交换保持时空一致。 |
| [**DrivingWorld**: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) <!-- paper:arxiv-2412-19505 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/YvanYin/DrivingWorld?style=flat-square&logo=github&label=Stars)](https://github.com/YvanYin/DrivingWorld) | DrivingWorld 用 GPT 式自回归模型建模驾驶视频，分别预测跨帧状态和帧内标记，并用掩码与损失加权减少长序列生成中的漂移。 |
| [**InfinityDrive**: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) <!-- paper:arxiv-2412-01522 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://metadrivescape.github.io/papers_project/InfinityDrive/page.html) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及时空建模。 |
| [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) <!-- paper:arxiv-2405-05956 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/sreeramsa/DriveSim?style=flat-square&logo=github&label=Stars)](https://github.com/sreeramsa/DriveSim) | 论文对道路场景的视觉演化进行生成或预测，摘要涉及大语言模型。 |
| [**GAIA-1**: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) <!-- paper:gaia-1 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wayve.ai/thinking/introducing-gaia1/) | 把视频、文本与驾驶动作编码为离散标记，以预测下一标记的方式学习道路场景动态。 |
<!-- topic-world-model-video-generation:end -->

<!-- topic-world-model-latent-world-models:start -->

<a name="topic-world-model-latent-world-models"></a>

### Latent World Models

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**AffordDrive3D**: Affordance-Aware World-Action Modeling with Spatial Understanding](https://arxiv.org/abs/2610.11060) <!-- paper:arxiv-2610-11060 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://afforddrive3d.github.io/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言建模、自车动作或轨迹条件。 |
| [**APLaW-V2X**: Asynchronous Persistent Latent Worlds for Cooperative Generative Planning](https://arxiv.org/abs/2611.35487) <!-- paper:arxiv-2611-35487 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。 |
| [**AR-WAM**: efficient streaming world-action modeling for autonomous driving](https://arxiv.org/abs/2611.21851) <!-- paper:arxiv-2611-21851 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。 |
| [**Auto-JEPA**: A Latent World Model of Continuous Intent for End-to-End Autonomous Driving](https://arxiv.org/abs/2607.29031) <!-- paper:arxiv-2607-29031 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及检索增强、潜空间表征、鸟瞰图表征。 |
| [**BrainWAM**: Action-Space Coordination of Semantic Priors and Predictive Dynamics for Autonomous Driving](https://arxiv.org/abs/2608.12854) <!-- paper:arxiv-2608-12854 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、视觉语言建模。 |
| [**CoWorld-VLA**: Thinking in a Multi-Expert World Model for Autonomous Driving](https://arxiv.org/abs/2605.10426) <!-- paper:arxiv-2605-10426 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/AFARI-Research/CoWorld-VLA?style=flat-square&logo=github&label=Stars)](https://github.com/AFARI-Research/CoWorld-VLA) | 论文学习驾驶环境的状态及其演化规律，摘要涉及分步推理、视觉语言动作建模、扩散模型。 |
| [**DA-WAM**: Decision-Aligned Future Latents for Driving World Models](https://arxiv.org/abs/2608.19085) <!-- paper:arxiv-2608-19085 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。 |
| [Diffusion Transformer World-Action Model for AV Scene Prediction](https://arxiv.org/abs/2606.12987) <!-- paper:arxiv-2606-12987 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及扩散 Transformer、扩散模型、自车动作或轨迹条件。 |
| [**Dreamer-SAC**: Off-Policy Learning in Latent World Models for Sample-Efficient Autonomous Driving](https://arxiv.org/abs/2608.10386) <!-- paper:arxiv-2608-10386 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。 |
| [**Drive-HWM**: Hierarchical World Models for Dynamic-Latent Guided Autonomous Driving](https://arxiv.org/abs/2609.03572) <!-- paper:arxiv-2609-03572 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及层级或多尺度建模。 |
| [**DriveCache**: Action-Aware Caching for Driving World Model Inference](https://arxiv.org/abs/2608.16354) <!-- paper:arxiv-2608-16354 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及扩散模型。 |
| [**Driver-WM**: A Driver-Centric Traffic-Conditioned Latent World Model for In-Cabin Dynamics Rollout](https://eccv.ecva.net/virtual/2026/poster/3775) <!-- paper:arxiv-2605-05092 --> | ECCV 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及潜空间表征。 |
| [**DriveUniTok**: A Unified Multimodal Tokenizer for Driving World-Action Models](https://arxiv.org/abs/2610.35044) <!-- paper:arxiv-2610-35044 --> | arXiv 2026 | — | 论文建模驾驶场景的三维传感观测，摘要涉及扩散模型、强化学习、自车动作或轨迹条件。 |
| [**DriveVLA-W0**: World Models Amplify Data Scaling Law in Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d70423f59c5fdd24f0dd3fa52e34623-Abstract-Conference.html) <!-- paper:arxiv-2510-12796 --> | ICLR 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、自回归预测、鸟瞰图表征。 |
| [**DriveWLA**: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving](https://arxiv.org/abs/2610.17903) <!-- paper:arxiv-2610-17903 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言建模、强化学习、模仿学习。 |
| [Geographic Diversity Beats Data Volume for Cross-Domain Generalization in Zero-Label JEPA Driving World Models](https://arxiv.org/abs/2607.04500) <!-- paper:arxiv-2607-04500 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。 |
| [**GeoWM**: Efficient Direct World Modeling in Explicit Geometry](https://arxiv.org/abs/2610.07381) <!-- paper:arxiv-2610-07381 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。 |
| [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) <!-- paper:arxiv-2608-11601 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及自车动作或轨迹条件、反事实场景。 |
| [**HyWorldVLA**: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving](https://arxiv.org/abs/2607.20988) <!-- paper:arxiv-2607-20988 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征。 |
| [**LandV**: Multimodal World Modeling for Autonomous Driving via Modality-Aligned Asymmetric Dual-Stream Architecture](https://arxiv.org/abs/2611.38945) <!-- paper:arxiv-2611-38945 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。 |
| [Latent World Models for Automated Driving: A Unified Taxonomy, Evaluation Framework, and Open Challenges](https://arxiv.org/abs/2603.09086) <!-- paper:arxiv-2603-09086 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、离散标记化。 |
| [**LIDAR-AD**: A Decoder-Free Latent-Interaction Dreamer with Action-Residual Chains for Autonomous Driving](https://arxiv.org/abs/2607.11964) <!-- paper:arxiv-2607-11964 --> | arXiv 2026 | — | 论文建模驾驶场景的三维传感观测，摘要涉及潜空间表征。 |
| [**M⁴World**: A Multi-view Multimodal Driving World Model for Interactive Object Manipulation and Minute-long Streaming](https://arxiv.org/abs/2607.14005) <!-- paper:arxiv-2607-14005 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及点云表示。 |
| [Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving](https://arxiv.org/abs/2611.22691) <!-- paper:arxiv-2611-22691 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习、反事实场景、多智能体交互。 |
| [**MM-Future**: Multi-Mode Joint World-Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) <!-- paper:arxiv-2609-20377 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及扩散 Transformer、注意力或 Transformer。 |
| [**MomWorld**: Momentum-Aware Latent World Model for Long-Horizon Autonomous Driving](https://arxiv.org/abs/2609.33737) <!-- paper:arxiv-2609-33737 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征。 |
| [**OmniPersist**: Persistent Dynamic World Modeling via Coupled Panoramic Evolution](https://arxiv.org/abs/2611.32473) <!-- paper:arxiv-2611-32473 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://omnipersist.github.io/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及扩散模型。 |
| [Orbis 2: A Hierarchical World Model for Driving](https://arxiv.org/abs/2607.15898) <!-- paper:arxiv-2607-15898 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lmb-freiburg.github.io/orbis2.github.io/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及反事实场景、层级或多尺度建模。 |
| [**RAYNOVA**: Scale-Temporal Autoregressive World Modeling in Ray Space](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_RAYNOVA_Scale-Temporal_Autoregressive_World_Modeling_in_Ray_Space_CVPR_2026_paper.html) <!-- paper:arxiv-2602-20685 --> | CVPR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://raynova-ai.github.io/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。 |
| [**ReactDrive**: Self-Reactive Driving World Model](https://arxiv.org/abs/2611.27024) <!-- paper:arxiv-2611-27024 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://reactdrive.github.io/) | ReactDrive 研究驾驶世界模型如何在只给定历史和自车动作时产生其他交通参与者的反应。 |
| [**ReDrive**: Shaping Representations with World Modeling for End-to-End Driving](https://arxiv.org/abs/2609.33854) <!-- paper:arxiv-2609-33854 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律。 |
| [Rethinking Driving World Model as Synthetic Data Generator for Perception Tasks](https://proceedings.iclr.cc/paper_files/paper/2026/hash/db6caae0f83e45e454e2215f07e7c5af-Abstract-Conference.html) <!-- paper:arxiv-2510-19195 --> | ICLR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wm-research.github.io/Dream4Drive/) | 论文学习驾驶环境的状态及其演化规律。 |
| [**SafeDriveVLA**: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) <!-- paper:arxiv-2610-20609 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/ASGuard-UCI/safedrive-vla?style=flat-square&logo=github&label=Stars)](https://github.com/ASGuard-UCI/safedrive-vla) | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、大语言模型、自然语言指令。 |
| [Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles](https://arxiv.org/abs/2609.04364) <!-- paper:arxiv-2609-04364 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律。 |
| [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) <!-- paper:arxiv-2606-01935 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及离散标记化。 |
| [**WALT**: Learning World-Model-Aligned Latent Trajectories for Autonomous Driving](https://arxiv.org/abs/2609.30436) <!-- paper:arxiv-2609-30436 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。 |
| [**World4Scorer**: Outcome-Grounded World Modeling for Autonomous Driving](https://arxiv.org/abs/2609.36438) <!-- paper:arxiv-2609-36438 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律。 |
| [**WorldVLM**: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) <!-- paper:arxiv-2603-14497 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言建模。 |
| [**X-Mind**: Efficient Visual Chain-of-Thought via Predictive World Model for End-to-End Driving](https://arxiv.org/abs/2606.28758) <!-- paper:arxiv-2606-28758 --> | arXiv 2026 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、交通规范、鸟瞰图表征。 |
| [**DualTopo**: Spatio-Temporal Lane Graph Generation with Dual Latent World Models and Parallel Query Supervision](https://arxiv.org/abs/2507.23325) <!-- paper:arxiv-2507-23325 --> | arXiv 2025 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及时空建模。 |
| [Enhancing End-to-End Autonomous Driving with Latent World Model](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6aa4967920e495e90aeeaa3acf18d019-Abstract-Conference.html) <!-- paper:arxiv-2406-08481 --> | ICLR 2025 | [![GitHub stars](https://img.shields.io/github/stars/BraveGroup/LAW?style=flat-square&logo=github&label=Stars)](https://github.com/BraveGroup/LAW) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。 |
| [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Epona_Autoregressive_Diffusion_World_Model_for_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:arxiv-2506-24113 --> | ICCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/Kevin-thu/Epona?style=flat-square&logo=github&label=Stars)](https://github.com/Kevin-thu/Epona) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://kevin-thu.github.io/Epona/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。 |
| [Generating Multimodal Driving Scenes via Next-Scene Prediction](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Generating_Multimodal_Driving_Scenes_via_Next-Scene_Prediction_CVPR_2025_paper.html) <!-- paper:arxiv-2503-14945 --> | CVPR 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://yanhaowu.github.io/UMGen/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。 |
| [**InDRiVE**: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement](https://arxiv.org/abs/2512.18850) <!-- paper:arxiv-2512-18850 --> | arXiv 2025 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习。 |
| [**LongDWM**: Cross-Granularity Distillation for Building a Long-Term Driving World Model](https://arxiv.org/abs/2506.01546) <!-- paper:arxiv-2506-01546 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://Wang-Xiaodong1899.github.io/longdwm/) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。 |
| [**MUVO**: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://doi.org/10.1109/IV64158.2025.11097718) <!-- paper:arxiv-2311-11762 --> | IEEE IV 2025 | — | 论文学习驾驶环境的状态及其演化规律。 |
| [Think Before You Drive: World Model-Inspired Multimodal Grounding for Autonomous Vehicles](https://arxiv.org/abs/2512.03454) <!-- paper:arxiv-2512-03454 --> | arXiv 2025 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及检索增强、分步推理、大语言模型。 |
| [Unlocking Efficient Vehicle Dynamics Modeling via Analytic World Models](https://arxiv.org/abs/2502.10012) <!-- paper:arxiv-2502-10012 --> | arXiv 2025 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及反事实场景。 |
| [World Model-Based End-to-End Scene Generation for Accident Anticipation in Autonomous Driving](https://arxiv.org/abs/2507.12762) <!-- paper:arxiv-2507-12762 --> | arXiv 2025 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及时空建模。 |
| [**CarDreamer**: Open-Source Learning Platform for World Model based Autonomous Driving](https://arxiv.org/abs/2405.09111) <!-- paper:arxiv-2405-09111 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/ucd-dare/CarDreamer?style=flat-square&logo=github&label=Stars)](https://github.com/ucd-dare/CarDreamer) | CarDreamer 提供基于 CARLA 的开源训练和测试环境，帮助研究者在复杂驾驶场景中使用世界模型训练强化学习策略。 |
| [**Copilot4D**: Learning Unsupervised World Models for Autonomous Driving via Discrete Diffusion](https://proceedings.iclr.cc/paper_files/paper/2024/hash/1d41343cf93afd6456db3d1820ce1a58-Abstract-Conference.html) <!-- paper:copilot4d --> | ICLR 2024 | — | 先用 VQ-VAE 将复杂传感器观测编码成离散标记，再以离散扩散预测未来点云。 |
| [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) <!-- paper:arxiv-2412-09627 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/wzzheng/Doe?style=flat-square&logo=github&label=Stars)](https://github.com/wzzheng/Doe) | 论文学习驾驶环境的状态及其演化规律，摘要涉及离散标记化、自车动作或轨迹条件、注意力或 Transformer。 |
| [From Imitation to Exploration: End-to-end Autonomous Driving based on World Model](https://arxiv.org/abs/2410.02253) <!-- paper:arxiv-2410-02253 --> | arXiv 2024 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习。 |
| [**GenAD**: Generalized Predictive Model for Autonomous Driving](https://arxiv.org/abs/2403.09630) <!-- paper:arxiv-2403-09630 --> | arXiv 2024 | — | GenAD 使用配有文本描述的大规模网络驾驶视频进行训练，在潜扩散模型中增加时序模块，用于预测不同驾驶环境中的未来画面。 |
| [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) <!-- paper:arxiv-2409-15730 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/Sephirex-X/LatentDriver?style=flat-square&logo=github&label=Stars)](https://github.com/Sephirex-X/LatentDriver) | 论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。 |
| [Mitigating Covariate Shift in Imitation Learning for Autonomous Vehicles Using Latent Space Generative World Models](https://arxiv.org/abs/2409.16663) <!-- paper:arxiv-2409-16663 --> | arXiv 2024 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征、注意力或 Transformer。 |
| [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) <!-- paper:arxiv-2412-08410 --> | arXiv 2024 | — | 论文学习驾驶环境的状态及其演化规律。 |
| [**ADriver-I**: A General World Model for Autonomous Driving](https://arxiv.org/abs/2311.13549) <!-- paper:arxiv-2311-13549 --> | arXiv 2023 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及扩散模型。 |
| [Categorical Traffic Transformer: Interpretable and Diverse Behavior Prediction with Tokenized Latent](https://arxiv.org/abs/2311.18307) <!-- paper:arxiv-2311-18307 --> | arXiv 2023 | — | 论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。 |
| [**TrafficBots**: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://doi.org/10.1109/ICRA48891.2023.10161243) <!-- paper:trafficbots --> | ICRA 2023 | [![GitHub stars](https://img.shields.io/github/stars/zhejz/TrafficBots?style=flat-square&logo=github&label=Stars)](https://github.com/zhejz/TrafficBots) | 把数据驱动交通仿真写成多智能体世界模型，以导航目标和潜在驾驶风格控制交通参与者。 |
<!-- topic-world-model-latent-world-models:end -->

<!-- topic-world-model-scene-prediction-and-generation:start -->

<a name="topic-world-model-scene-prediction-and-generation"></a>

### Other Scene Prediction and Generation Methods

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Apollo World: Building Driveable Worlds at Scale](https://arxiv.org/abs/2611.36445) <!-- paper:arxiv-2611-36445 --> | arXiv 2026 | — | 论文建模驾驶场景的三维传感观测。 |
| [Bridging Scene Generation and Planning: Driving with World Model via Unifying Vision and Motion Representation](https://arxiv.org/abs/2603.14948) <!-- paper:arxiv-2603-14948 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/TabGuigui/WorldDrive?style=flat-square&logo=github&label=Stars)](https://github.com/TabGuigui/WorldDrive) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。 |
| [**CaFe**: Causally Faithful Conditional Traffic Scenario Generation](https://arxiv.org/abs/2611.22855) <!-- paper:arxiv-2611-22855 --> | arXiv 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及反事实场景、自然语言指令。 |
| [**CrashDojo**: Accident-Grounded World Models as Closed-Loop Safety Examiners for Autonomous Driving Planners](https://arxiv.org/abs/2611.35682) <!-- paper:arxiv-2611-35682 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/HaoyunT/CrashDojo?style=flat-square&logo=github&label=Stars)](https://github.com/HaoyunT/CrashDojo) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://crashdojo.github.io/) | 论文构建面向驾驶研究的数据集或评测基准。 |
| [**CRISP**: A Spatiotemporal Camera-Radar Backbone for Driving via Forecasting-Based World-Model Pretraining](https://arxiv.org/abs/2607.04541) <!-- paper:arxiv-2607-04541 --> | arXiv 2026 | — | 论文建模驾驶场景的三维传感观测，摘要涉及鸟瞰图表征、点云表示。 |
| [**Discrete-WAM**: Unified Discrete Vision-Action Token Editing for World-Policy Learning](https://arxiv.org/abs/2606.05645) <!-- paper:arxiv-2606-05645 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件、反事实场景、层级或多尺度建模。 |
| [Driving World Models Move the Camera, Not the Scene](https://arxiv.org/abs/2611.15260) <!-- paper:arxiv-2611-15260 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://joefeng0571.github.io/retime-compose/) | 论文建模驾驶场景的三维传感观测。 |
| [Efficient World-Model Planning via Physics-Guided Search Distillation](https://arxiv.org/abs/2611.24171) <!-- paper:arxiv-2611-24171 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**GEM**: Generating LiDAR World Model via Deformable Mamba](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_GEM_Generating_LiDAR_World_Model_via_Deformable_Mamba_CVPR_2026_paper.html) <!-- paper:arxiv-2605-07326 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/wuyang98/GEM?style=flat-square&logo=github&label=Stars)](https://github.com/wuyang98/GEM) | 论文建模驾驶场景的三维传感观测，摘要涉及鸟瞰图表征、点云表示、反事实场景。 |
| [**GuidedWAM**: Training-Free Energy Guidance for World Action Models in Autonomous Driving](https://arxiv.org/abs/2611.07912) <!-- paper:arxiv-2611-07912 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**HEAT**: Heterogeneous End-to-End Autonomous Driving via Trajectory-Guided World Models](https://arxiv.org/abs/2605.19631) <!-- paper:arxiv-2605-19631 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**HelloWorld**: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) <!-- paper:arxiv-2609-28931 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://helloworld-4d.github.io) | 论文建模驾驶场景的三维传感观测，摘要涉及跨视角一致性建模、道路地图或三维布局、反事实场景。 |
| [Imagine Smarter, Drive Faster: Efficient World Modeling for Decision-Aware Autonomous Driving](https://arxiv.org/abs/2611.28779) <!-- paper:arxiv-2611-28779 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/MoyangSensei/FastWorld?style=flat-square&logo=github&label=Stars)](https://github.com/MoyangSensei/FastWorld) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。 |
| [**LaGen**: Towards Autoregressive LiDAR Scene Generation](https://eccv.ecva.net/virtual/2026/poster/4888) <!-- paper:arxiv-2511-21256 --> | ECCV 2026 | [![GitHub stars](https://img.shields.io/github/stars/szzhou88/LaGen?style=flat-square&logo=github&label=Stars)](https://github.com/szzhou88/LaGen) | 论文建模驾驶场景的三维传感观测，摘要涉及自回归预测。 |
| [Learning to Interact in Multi-Agent Self-Play for Controllable Autonomous Driving Scenario Generation](https://arxiv.org/abs/2611.24876) <!-- paper:arxiv-2611-24876 --> | arXiv 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及多智能体交互。 |
| [Long-Horizon Consistent and Interaction-Aware World Models for Multi-Style End-to-End Driving](https://arxiv.org/abs/2609.03225) <!-- paper:arxiv-2609-03225 --> | arXiv 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、注意力或 Transformer。 |
| [Long-term Traffic Simulation via Structured Autoregressive Modeling](https://eccv.ecva.net/virtual/2026/poster/5085) <!-- paper:arxiv-2606-31209 --> | ECCV 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及大语言模型、自回归预测。 |
| [**MORE**: Learning Motion-Oriented Registers for Driving World Models and Planning](https://arxiv.org/abs/2610.14871) <!-- paper:arxiv-2610-14871 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。 |
| [Multi-Agent Embodied Autonomous Driving (MAEAD): From V2X Information Exchange to Shared World Models](https://arxiv.org/abs/2606.13840) <!-- paper:arxiv-2606-13840 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/dl-m9/Multi-Agent-Embodied-Autonomous-Driving?style=flat-square&logo=github&label=Stars)](https://github.com/dl-m9/Multi-Agent-Embodied-Autonomous-Driving) | 论文对交通参与者及其交互过程进行建模，摘要涉及多智能体交互。 |
| [NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation](https://arxiv.org/abs/2606.03159) <!-- paper:arxiv-2606-03159 --> | arXiv 2026 | — | 论文搭建或改进自动驾驶仿真流程，摘要涉及扩散模型、自车动作或轨迹条件。 |
| [**PhysWAM**: Physically Consistent World Action Model for Autonomous Driving](https://arxiv.org/abs/2609.37970) <!-- paper:arxiv-2609-37970 --> | arXiv 2026 | — | 论文建模驾驶场景的三维传感观测，摘要涉及自车动作或轨迹条件、注意力或 Transformer。 |
| [**ReWAM**: Reciprocal World Action Models for Interactive Autonomous Driving](https://arxiv.org/abs/2609.39245) <!-- paper:arxiv-2609-39245 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及流匹配、层级或多尺度建模。 |
| [Risk-Aware World Model Predictive Control for Generalizable End-to-End Autonomous Driving](https://arxiv.org/abs/2602.23259) <!-- paper:arxiv-2602-23259 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及模型预测控制。 |
| [See Tomorrow, Act Today: Foresight-Driven Autonomous Driving](https://arxiv.org/abs/2605.07195) <!-- paper:arxiv-2605-07195 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [Self-Aware Active Learning Enables Continual Improvement in Autonomous Driving](https://arxiv.org/abs/2608.29772) <!-- paper:arxiv-2608-29772 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、模仿学习。 |
| [**SilentWAM**: Planning in the Masked State of a Diffusion World Model](https://arxiv.org/abs/2611.29125) <!-- paper:arxiv-2611-29125 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving](https://arxiv.org/abs/2611.05072) <!-- paper:arxiv-2611-05072 --> | arXiv 2026 | — | 论文对交通参与者及其交互过程进行建模。 |
| [Vega: Learning to Drive with Natural Language Instructions](https://arxiv.org/abs/2603.25741) <!-- paper:arxiv-2603-25741 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/zuosc19/Vega?style=flat-square&logo=github&label=Stars)](https://github.com/zuosc19/Vega) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模、自回归预测。 |
| [**WAM-Sim0.1**: World Anchored Memory Meets Online RL for Consistent and Realistic Driving Simulation](https://arxiv.org/abs/2611.07939) <!-- paper:arxiv-2611-07939 --> | arXiv 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://fudan-generative-vision.github.io/WAM-Sim) | 论文对交通参与者及其交互过程进行建模，摘要涉及视觉语言建模、层级或多尺度建模。 |
| [World Action Critic (WAC) Model: Joint Foresight and Criticism for Policy Learning](https://arxiv.org/abs/2610.22825) <!-- paper:arxiv-2610-22825 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及反事实场景。 |
| [World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning](https://arxiv.org/abs/2607.10630) <!-- paper:arxiv-2607-10630 --> | arXiv 2026 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及自回归预测、反事实场景、多智能体交互。 |
| [**Cosmos-Drive-Dreams**: Scalable Synthetic Driving Data Generation with World Foundation Models](https://arxiv.org/abs/2506.09042) <!-- paper:arxiv-2506-09042 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://research.nvidia.com/labs/toronto-ai/cosmos_drive_dreams/) | Cosmos-Drive-Dreams 用世界基础模型批量生成多样的驾驶视频，补充真实数据中较难采集的场景，并探索合成数据对驾驶感知和策略训练的作用。 |
| [Dream to Drive with Predictive Individual World Model](https://doi.org/10.1109/TIV.2024.3408830) <!-- paper:arxiv-2501-16733 --> | IEEE T-IV 2025 | [![GitHub stars](https://img.shields.io/github/stars/gaoyinfeng/PIWM?style=flat-square&logo=github&label=Stars)](https://github.com/gaoyinfeng/PIWM) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习。 |
| [**DriVerse**: Navigation World Model for Driving Simulation via Multimodal Trajectory Prompting and Motion Alignment](https://arxiv.org/abs/2504.18576) <!-- paper:arxiv-2504-18576 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/shalfun/DriVerse?style=flat-square&logo=github&label=Stars)](https://github.com/shalfun/DriVerse) | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [From Forecasting to Planning: Policy World Model for Collaborative State-Action Prediction](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c3b3c5f9297ad0012cfe7188c34cea0e-Abstract-Conference.html) <!-- paper:arxiv-2510-19654 --> | NeurIPS 2025 | [![GitHub stars](https://img.shields.io/github/stars/6550Zhao/Policy-World-Model?style=flat-square&logo=github&label=Stars)](https://github.com/6550Zhao/Policy-World-Model) | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**GAIA-2**: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) <!-- paper:gaia-2 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wayve.ai/thinking/gaia-2/) | 以潜空间扩散模型生成跨相机一致的驾驶视频，支持条件化控制自车运动、交通参与者、道路语义和环境因素。 |
| [**GEM**: A Generalizable Ego-Vision Multimodal World Model for Fine-Grained Ego-Motion, Object Dynamics, and Scene Composition Control](https://openaccess.thecvf.com/content/CVPR2025/html/Hassan_GEM_A_Generalizable_Ego-Vision_Multimodal_World_Model_for_Fine-Grained_Ego-Motion_CVPR_2025_paper.html) <!-- paper:arxiv-2412-11198 --> | CVPR 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://vita-epfl.github.io/GEM.github.io/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自回归预测。 |
| [**ImagiDrive**: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) <!-- paper:arxiv-2508-11428 --> | arXiv 2025 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。 |
| [**MindDrive**: An All-in-One Framework Bridging World Models and Vision-Language Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2512.04441) <!-- paper:arxiv-2512-04441 --> | arXiv 2025 | — | 论文搭建或改进自动驾驶仿真流程，摘要涉及视觉语言建模、反事实场景。 |
| [**ReSim**: Reliable World Simulation for Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f502981cbe221d857ad409450a7917c3-Abstract-Conference.html) <!-- paper:arxiv-2506-09981 --> | NeurIPS 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://opendrivelab.com/ReSim) | ReSim 混合真人驾驶日志与仿真中的非专家动作来训练可控世界模型，再用 Video2Reward 从预测视频估计奖励，辅助评估候选驾驶动作。 |
| [**STAGE**: A Stream-Centric Generative World Model for Long-Horizon Driving-Scene Simulation](https://arxiv.org/abs/2506.13138) <!-- paper:arxiv-2506-13138 --> | arXiv 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://4dvlab.github.io/STAGE/) | 论文搭建或改进自动驾驶仿真流程，摘要涉及层级或多尺度建模。 |
| [Generating Out-Of-Distribution Scenarios Using Language Models](https://arxiv.org/abs/2411.16554) <!-- paper:arxiv-2411-16554 --> | arXiv 2024 | — | 论文搭建或改进自动驾驶仿真流程，摘要涉及大语言模型。 |
| [**Imagine-2-Drive**: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) <!-- paper:arxiv-2411-10171 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://anantagrg.github.io/Imagine-2-Drive.github.io/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及扩散模型。 |
| [**SceneDiffuser**: Efficient and Controllable Driving Simulation Initialization and Rollout](https://proceedings.neurips.cc/paper_files/paper/2024/hash/64ff8d0bf0b0fe2b872a42a0de9668f8-Abstract-Conference.html) <!-- paper:arxiv-2412-12129 --> | NeurIPS 2024 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及大语言模型。 |
| [Language-Guided Traffic Simulation via Scene-Level Diffusion](https://arxiv.org/abs/2306.06344) <!-- paper:arxiv-2306-06344 --> | arXiv 2023 | — | 论文对交通参与者及其交互过程进行建模，摘要涉及扩散模型。 |
| [Symphony: Learning Realistic and Diverse Agents for Autonomous Driving Simulation](https://arxiv.org/abs/2205.03195) <!-- paper:arxiv-2205-03195 --> | arXiv 2022 | — | 论文搭建或改进自动驾驶仿真流程，摘要涉及层级或多尺度建模。 |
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

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Integrated safety-critical motion planning and control strategy for emergency lane changes of autonomous vehicles](https://www.sciencedirect.com/science/article/abs/pii/S0967066126005083) <!-- paper:doi-10-1016-j-conengprac-2026-107265 --> | Control Engineering Practice 2027 | — | 面向紧急换道，将带稳态转向约束的轨迹生成与高相对阶控制障碍函数驱动的模型预测控制联动，并通过仿真和实车验证。 |
| [Safe motion planner for autonomous driving based on LPV MPC and reachability analysis](https://doi.org/10.1016/j.conengprac.2024.105932) <!-- paper:doi-10-1016-j-conengprac-2024-105932 --> | Control Engineering Practice 2024 | — | 将线性参数变化模型预测控制与可达性分析相结合，规划自动驾驶车辆的安全运动。 |
| [Probabilistic Traversability Model for Risk-Aware Motion Planning in Off-Road Environments](https://doi.org/10.1109/iros55552.2023.10341350) <!-- paper:doi-10-1109-iros55552-2023-10341350 --> | IROS 2023 | — | 建立越野地形可通行性的概率模型，将地形风险纳入运动规划以处理地面条件的不确定性。 |
| [Real-Time Capable Decision Making for Autonomous Driving Using Reachable Sets](https://arxiv.org/abs/2309.12289) <!-- paper:arxiv-2309-12289 --> | arXiv 2023 | — | 使用车辆行驶的可达集分析候选行为，在自动驾驶决策中兼顾实时求解与安全验证。 |
<!-- topic-planning-control-safety-and-reachability:end -->

<!-- topic-planning-control-mpc-and-motion-control:start -->

<a name="topic-planning-control-mpc-and-motion-control"></a>

### Model Predictive Control and Motion Control

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving](https://doi.org/10.48550/arXiv.2610.18167) <!-- paper:arxiv-2610-18167 --> | arXiv 2026 | — | 将可微分控制器嵌入端到端驾驶训练环路，使训练过程考虑下游控制器执行规划轨迹时的车辆响应。 |
| [Coordinated Steering and Driving Actuation for Autonomous Vehicle Drifting Using Physics-Guided SCvx NMPC](https://doi.org/10.3390/act15090456) <!-- paper:doi-10-3390-act15090456 --> | Actuators 2026 | — | 使用物理引导的逐次凸化非线性预测控制协调转向与驱动执行器，实现自动驾驶车辆的漂移运动。 |
| [MPC-Guided Policy Learning for Real-Time Integrated Longitudinal–Lateral–Vertical Vehicle Motion Control](https://doi.org/10.1109/tmech.2026.3735941) <!-- paper:doi-10-1109-tmech-2026-3735941 --> | IEEE/ASME T-Mech 2026 | — | 利用模型预测控制指导策略学习，支持车辆纵向、横向和垂向运动的实时一体化控制。 |
| [Friction-adaptive stochastic nonlinear model predictive control for autonomous vehicles](https://doi.org/10.1080/00423114.2023.2219791) <!-- paper:doi-10-1080-00423114-2023-2219791 --> | Vehicle System Dynamics 2024 | — | 在随机非线性模型预测控制中考虑道路摩擦不确定性，实现随附着条件变化的车辆运动控制。 |
| [Trajectory Planning and Control of Autonomous Vehicle Under Extreme Conditions Based on Autonomous Drift](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154033079254508380)<br>基于自主漂移的自动驾驶车辆极限工况轨迹规划与控制 <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-10-006 --> | 汽车工程 2024 | — | 用神经网络描述轮胎动力学，结合侧偏角与横摆角速度稳定边界，通过非线性模型预测控制规划并跟踪极限工况下的自主漂移轨迹。 |
| [Adaptive Control Strategy for Vehicle Yaw Stability Considering Dynamic Multi-objective Requirements](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154021707040936701)<br>考虑动态多目标需求的车辆横摆稳定性自适应控制策略 <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-12-018 --> | 汽车工程 2024 | — | 根据附着系数和车速构造动态稳定域，量化车辆失稳风险，并通过动态多目标映射在线调节模型预测控制器。 |
<!-- topic-planning-control-mpc-and-motion-control:end -->

<!-- topic-planning-control-driving-planners-and-policies:start -->

<a name="topic-planning-control-driving-planners-and-policies"></a>

### Planning, Trajectories and Driving Policies

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**AXE**: AlpaSim E2E Closed Loop Challenge Technical Report](https://arxiv.org/abs/2611.30511) <!-- paper:arxiv-2611-30511 --> | arXiv 2026 | — | 论文研究驾驶决策、轨迹规划或车辆控制，主要方法是利用学习或基于模型的方法生成和评估驾驶动作。 |
| [**ForeseeDrive**: Future-Token Conditioning for Anticipatory Generative Driving](https://arxiv.org/abs/2611.14286) <!-- paper:arxiv-2611-14286 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [From Proxy Learning to Driving Decisions: A Transfer-Based Framework for Evaluating Future-Aware Autonomous Driving Planners](https://arxiv.org/abs/2609.02688) <!-- paper:arxiv-2609-02688 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**OSWAM**: An Effective World Action Model with One-Step Action Generation](https://arxiv.org/abs/2610.35850) <!-- paper:arxiv-2610-35850 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。 |
| [**TrajWAM**: Trajectory-Conditioned Future Learning for Vision-Language Driving](https://arxiv.org/abs/2611.24192) <!-- paper:arxiv-2611-24192 --> | arXiv 2026 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。 |
| [**WAM-Flow**: Parallel Coarse-to-Fine Motion Planning via Discrete Flow Matching for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_WAM-Flow_Parallel_Coarse-to-Fine_Motion_Planning_via_Discrete_Flow_Matching_for_CVPR_2026_paper.html) <!-- paper:arxiv-2512-06112 --> | CVPR 2026 | [![GitHub stars](https://img.shields.io/github/stars/fudan-generative-vision/WAM-Flow?style=flat-square&logo=github&label=Stars)](https://github.com/fudan-generative-vision/WAM-Flow) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模、流匹配。 |
| [Flow Matching-Based Autonomous Driving Planning with Advanced Interactive Behavior Modeling](https://papers.neurips.cc/paper_files/paper/2025/hash/36d1e8aa9ceec3b781682bf5e63c31bf-Abstract-Conference.html) <!-- paper:arxiv-2510-11083 --> | NeurIPS 2025 | [![GitHub stars](https://img.shields.io/github/stars/DiffusionAD/Flow-Planner?style=flat-square&logo=github&label=Stars)](https://github.com/DiffusionAD/Flow-Planner) | 使用流匹配生成自动驾驶轨迹，并显式建模交通参与者之间的交互行为。 |
| [Intelligent Vehicle Driving Decisions and Longitudinal–Lateral Trajectory Planning Considering Road Surface State Mutation](https://www.mdpi.com/2076-0825/14/9/431) <!-- paper:doi-10-3390-act14090431 --> | Actuators 2025 | — | 考虑路面附着状态突变，将驾驶决策与纵向、横向轨迹规划联动，使轨迹适应路面条件变化。 |
| [Predictive Ecological Cooperative Control of Electric Vehicles Platoon on Hilly Roads](https://doi.org/10.1186/s10033-025-01187-w) <!-- paper:doi-10-1186-s10033-025-01187-w --> | Chinese Journal of Mechanical Engineering 2025 | — | 利用坡度预览对电动车队进行预测式协同控制，在车间协同约束下优化坡道路段能耗。 |
| [Dual-layer Path Planning for Intelligent Vehicles Informing Tire-road Friction Limits](https://zgglxb.chd.edu.cn/CN/lexeme/showArticleByLexeme.do?articleID=5206)<br>考虑胎路附着极限的智能汽车双层路径规划 <!-- paper:doi-10-19721-j-cnki-1001-7372-2025-10-030 --> | 中国公路学报 2025 | — | 设计考虑胎路附着极限的双层路径规划，使规划路径适应路面附着约束。 |
| [Adaptive Planning and Control with Time-Varying Tire Models for Autonomous Racing Using Extreme Learning Machine](https://doi.org/10.1109/icra57147.2024.10610848) <!-- paper:doi-10-1109-icra57147-2024-10610848 --> | ICRA 2024 | — | 以极限学习机更新时变轮胎模型，并将其纳入自动驾驶赛车的自适应规划和控制。 |
| [**PlanAgent**: A Multi-modal Large Language Agent for Closed-loop Vehicle Motion Planning](https://arxiv.org/abs/2406.01587) <!-- paper:arxiv-2406-01587 --> | arXiv 2024 | — | PlanAgent 使用多模态语言智能体理解驾驶情境并生成运动规划策略，重点评估其在闭环以及长尾驾驶场景中的表现。 |
| [Safe and Efficient Trajectory Planning Considering Longitudinal and Lateral Coupled Limits](https://doi.org/10.1109/tvt.2024.3367125) <!-- paper:doi-10-1109-tvt-2024-3367125 --> | IEEE TVT 2024 | — | 把纵向与横向车辆运动的耦合极限加入轨迹规划，在可执行性约束下平衡通行效率与安全。 |
| [Solving Motion Planning Tasks with a Scalable Generative Model](https://arxiv.org/abs/2407.02797) <!-- paper:arxiv-2407-02797 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/HorizonRobotics/GUMP?style=flat-square&logo=github&label=Stars)](https://github.com/HorizonRobotics/GUMP) | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、自回归预测。 |
| [**SubjectDrive**: Scaling Generative Data in Autonomous Driving via Subject Control](https://arxiv.org/abs/2403.19438) <!-- paper:arxiv-2403-19438 --> | arXiv 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://subjectdrive.github.io/) | 论文研究自动驾驶中的决策、轨迹规划或动作生成。 |
| [**BEVGPT**: Generative Pre-trained Large Model for Autonomous Driving Prediction, Decision-Making, and Planning](https://arxiv.org/abs/2310.10357) <!-- paper:arxiv-2310-10357 --> | arXiv 2023 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。 |
| [Learning Policies for Automated Racing Using Vehicle Model Gradients](https://doi.org/10.1109/ojits.2023.3237977) <!-- paper:doi-10-1109-ojits-2023-3237977 --> | IEEE OJ-ITS 2023 | — | 在策略学习中利用可微车辆模型的梯度，对自动赛车的控制策略进行优化。 |
| [Hierarchical Model-Based Imitation Learning for Planning in Autonomous Driving](https://arxiv.org/abs/2210.09539) <!-- paper:arxiv-2210-09539 --> | arXiv 2022 | — | 论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及模仿学习、层级或多尺度建模。 |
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

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**DriveCtrl**: Conditioned Sim-to-Real Driving Video Generation](https://arxiv.org/abs/2605.15116) <!-- paper:arxiv-2605-15116 --> | arXiv 2026 | — | 论文对道路场景的视觉演化进行生成或预测。 |
| [AnyCar to Anywhere: Learning Universal Dynamics Model for Agile and Adaptive Mobility](https://doi.org/10.1109/icra55743.2025.11128396) <!-- paper:arxiv-2409-15783 --> | ICRA 2025 | [![GitHub stars](https://img.shields.io/github/stars/LeCAR-Lab/anycar?style=flat-square&logo=github&label=Stars)](https://github.com/LeCAR-Lab/anycar) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://lecar-lab.github.io/anycar/) | 研究跨车辆动力学泛化，通过学习通用动力学模型支持在不同车辆和场景下进行适应与控制。 |
| [**AIDE**: An Automatic Data Engine for Object Detection in Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Liang_AIDE_An_Automatic_Data_Engine_for_Object_Detection_in_Autonomous_CVPR_2024_paper.html) <!-- paper:doi-10-1109-cvpr52733-2024-01392 --> | CVPR 2024 | — | 构建服务于自动驾驶目标检测的自动化数据引擎，以数据采集和利用流程改进检测模型。 |
<!-- topic-adaptation-transfer-and-data:end -->

<!-- topic-adaptation-online-and-continual:start -->

<a name="topic-adaptation-online-and-continual"></a>

### Online and Continual Learning

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [Human-Guided Continual Learning for Personalized Decision-Making of Autonomous Driving](https://doi.org/10.1109/tits.2024.3524609) <!-- paper:doi-10-1109-tits-2024-3524609 --> | IEEE T-ITS 2025 | — | 根据人类接管示范持续更新驾驶决策策略，并以优先经验记忆和弹性权重巩固保留已习得的驾驶能力。 |
| [**AgentsCoDriver**: Large Language Model Empowered Collaborative Driving with Lifelong Learning](https://arxiv.org/abs/2404.06345) <!-- paper:arxiv-2404-06345 --> | arXiv 2024 | — | 论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。 |
| [Continuously Learning, Adapting, and Improving: A Dual-Process Approach to Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html) <!-- paper:leapad --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/PJLab-ADG/LeapAD?style=flat-square&logo=github&label=Stars)](https://github.com/PJLab-ADG/LeapAD) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/LeapAD/) | 用分析过程积累语言化驾驶经验，再通过微调让启发式过程快速使用这些经验。 |
<!-- topic-adaptation-online-and-continual:end -->

<!-- category-adaptation:end -->

<!-- category-datasets-simulation:start -->

<!-- intro-datasets-simulation:start -->

<a name="category-datasets-simulation"></a>

## 📊 Datasets, Simulation and Benchmarks · 60

Datasets, simulators, evaluation protocols and benchmarks for safety, physical consistency and closed-loop driving.

<!-- intro-datasets-simulation:end -->

<!-- topic-datasets-simulation-simulators-and-scenarios:start -->

<a name="topic-datasets-simulation-simulators-and-scenarios"></a>

### Simulators and Scenario Generation

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**WorldOcc**: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors](https://arxiv.org/abs/2611.36881) <!-- paper:arxiv-2611-36881 --> | arXiv 2026 | — | 论文搭建或改进自动驾驶仿真流程。 |
| [**DriveArena**: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_DriveArena_A_Closed-loop_Generative_Simulation_Platform_for_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:arxiv-2408-00415 --> | ICCV 2025 | — | DriveArena 由控制交通参与者的仿真器和生成相机观测的世界模型组成。 |
| [Promptable Closed-loop Traffic Simulation](https://proceedings.mlr.press/v270/tan25a.html) <!-- paper:arxiv-2409-05863 --> | CoRL 2025 | [![GitHub stars](https://img.shields.io/github/stars/Ariostgx/ProSim?style=flat-square&logo=github&label=Stars)](https://github.com/Ariostgx/ProSim) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://ariostgx.github.io/ProSim/) | 提出 ProSim 闭环交通仿真，使用文本、数值或类别提示控制交通参与者行为，并通过多智能体交互生成轨迹。 |
| [**SimWorld**: A Unified Benchmark for Simulator-Conditioned Scene Generation via World Model](https://arxiv.org/abs/2503.13952) <!-- paper:arxiv-2503-13952 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/Li-Zn-H/SimWorld?style=flat-square&logo=github&label=Stars)](https://github.com/Li-Zn-H/SimWorld) | 论文构建面向驾驶研究的数据集或评测基准。 |
| [**Sto-CAV**: A Distributed Simulation Platform for Connected and Automated Vehicles Running With Heterogeneous Technologies and Devices in the Loop](https://doi.org/10.1109/access.2025.3572358) <!-- paper:doi-10-1109-access-2025-3572358 --> | IEEE Access 2025 | — | 提供分布式网联自动驾驶仿真平台，通过将异构仿真工具和实物设备接入同一测试闭环开展验证。 |
| [**AD-VILS**: Implementation and Reliability Validation of Vehicle-in-the-Loop Simulation Platform for Evaluating Autonomous Driving Systems](https://doi.org/10.1109/access.2024.3492162) <!-- paper:doi-10-1109-access-2024-3492162 --> | IEEE Access 2024 | — | 构建面向高阶驾驶功能的车辆在环仿真平台，验证平台评估自动驾驶系统的可靠性。 |
| [**OASim**: an Open and Adaptive Simulator based on Neural Rendering for Autonomous Driving](https://arxiv.org/abs/2402.03830) <!-- paper:arxiv-2402-03830 --> | arXiv 2024 | [![GitHub stars](https://img.shields.io/github/stars/PJLab-ADG/OASim?style=flat-square&logo=github&label=Stars)](https://github.com/PJLab-ADG/OASim) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://pjlab-adg.github.io/OASim/) | 论文重建驾驶场景并支持视角变化下的渲染。 |
| [**SimGen**: Simulator-conditioned Driving Scene Generation](https://proceedings.neurips.cc/paper_files/paper/2024/hash/57c5a7c83b056d74bc97b7db36bd3649-Abstract-Conference.html) <!-- paper:arxiv-2406-09386 --> | NeurIPS 2024 | — | 论文搭建或改进自动驾驶仿真流程，摘要涉及鸟瞰图表征。 |
| [Testing Urban Interaction Scenarios Between Automated Vehicles and Vulnerable Road Users Using a Vehicle-in-The-Loop Test Bench and a Motion Laboratory](https://link.springer.com/chapter/10.1007/978-3-031-70392-8_112) <!-- paper:doi-10-1007-978-3-031-70392-8-112 --> | AVEC 2024 | — | 将车辆在环试验台与运动实验室结合，评估自动驾驶车辆与行人等弱势道路使用者的城市交互。 |
| [**MetaDrive**: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning](https://doi.org/10.1109/tpami.2022.3190471) <!-- paper:arxiv-2109-12674 --> | IEEE TPAMI 2023 | [![GitHub stars](https://img.shields.io/github/stars/metadriverse/metadrive?style=flat-square&logo=github&label=Stars)](https://github.com/metadriverse/metadrive) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://metadrive-simulator.readthedocs.io/) | 在 MetaDrive 中组合不同道路结构和交通情境，用可程序生成的场景评测强化学习驾驶策略的泛化能力。 |
| [**UniSim**: A Neural Closed-Loop Sensor Simulator](https://openaccess.thecvf.com/content/CVPR2023/html/Yang_UniSim_A_Neural_Closed-Loop_Sensor_Simulator_CVPR_2023_paper.html) <!-- paper:arxiv-2308-01898 --> | CVPR 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://waabi.ai/research/unisim/) | UniSim 从一段真实车辆日志构建可编辑的三维场景，将静态环境与移动对象分开建模，可渲染新自车轨迹下的相机和 LiDAR 数据，用于闭环测试。 |
| [Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1838feeb71c4b4ea524d0df2f7074245-Abstract-Datasets_and_Benchmarks.html) <!-- paper:arxiv-2310-08710 --> | NeurIPS 2023 | [![GitHub stars](https://img.shields.io/github/stars/waymo-research/waymax?style=flat-square&logo=github&label=Stars)](https://github.com/waymo-research/waymax) | Waymax 将真实驾驶数据转化为可大规模并行的多智能体仿真环境，支持比较自车规划与互动交通行为，并用于训练和评测驾驶策略。 |
| [An Environment for Autonomous Driving Decision-Making](https://github.com/Farama-Foundation/HighwayEnv) <!-- paper:highwayenv --> | HighwayEnv 2018 | [![GitHub stars](https://img.shields.io/github/stars/Farama-Foundation/HighwayEnv?style=flat-square&logo=github&label=Stars)](https://github.com/Farama-Foundation/HighwayEnv) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://highway-env.farama.org/) | 提供可配置的高速公路、匝道等驾驶环境，用于训练和比较自动驾驶战术决策算法。 |
| [Microscopic Traffic Simulation using SUMO](https://doi.org/10.1109/itsc.2018.8569938) <!-- paper:doi-10-1109-itsc-2018-8569938 --> | ITSC 2018 | [![GitHub stars](https://img.shields.io/github/stars/eclipse-sumo/sumo?style=flat-square&logo=github&label=Stars)](https://github.com/eclipse-sumo/sumo) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://eclipse.dev/sumo/) | 介绍 SUMO 的微观交通仿真方法与接口，用于构建交通网络和模拟交通参与者的运动。 |
| [**CARLA**: An Open Urban Driving Simulator](https://proceedings.mlr.press/v78/dosovitskiy17a.html) <!-- paper:arxiv-1711-03938 --> | CoRL 2017 | [![GitHub stars](https://img.shields.io/github/stars/carla-simulator/carla?style=flat-square&logo=github&label=Stars)](https://github.com/carla-simulator/carla) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://carla.org/) | CARLA 开放了带道路、交通工具与多类传感器的城市驾驶环境，可配置天气和交通场景，并提供用于比较驾驶策略的仿真基准。 |
<!-- topic-datasets-simulation-simulators-and-scenarios:end -->

<!-- topic-datasets-simulation-closed-loop-and-safety:start -->

<a name="topic-datasets-simulation-closed-loop-and-safety"></a>

### Closed-Loop Evaluation and Safety

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**RAMACoBench**: A Real-Time Asynchronous Closed-Loop Benchmark for Autonomous Driving under Realistic Temporal Constraints](https://arxiv.org/abs/2612.10347) <!-- paper:arxiv-2612-10347 --> | arXiv 2026 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [Can combined virtual-real testing speed up autonomous vehicle testing? Findings from AEB field experiments](https://doi.org/10.1016/j.commtr.2025.100216) <!-- paper:doi-10-1016-j-commtr-2025-100216 --> | Communications in Transportation Research 2025 | — | 结合虚拟与实地测试设计自动紧急制动试验，评估混合测试对测试效率的影响。 |
| [**Bench2Drive**: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) <!-- paper:arxiv-2406-03877 --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/Thinklab-SJTU/Bench2Drive?style=flat-square&logo=github&label=Stars)](https://github.com/Thinklab-SJTU/Bench2Drive) | Bench2Drive 在 CARLA 中构造不同驾驶能力对应的闭环场景，让研究者分别评估端到端驾驶模型处理交互和复杂道路情境的能力。 |
| [Comparison of Waymo rider-only crash data to human benchmarks at 7.1 million miles](https://doi.org/10.1080/15389588.2024.2380786) <!-- paper:arxiv-2312-12675 --> | Traffic Injury Prevention 2024 | — | 以 710 万英里的 Waymo 无安全员运行数据为样本，比较自动驾驶车辆和人类驾驶基准的碰撞率。 |
| [**NAVSIM**: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32768f7faf1995026ef9821c696f3404-Abstract-Datasets_and_Benchmarks_Track.html) <!-- paper:arxiv-2406-15349 --> | NeurIPS 2024 | [![GitHub stars](https://img.shields.io/github/stars/autonomousvision/navsim?style=flat-square&logo=github&label=Stars)](https://github.com/autonomousvision/navsim) | NAVSIM 利用真实驾驶数据创建非反应式仿真评测，并用多种安全和驾驶行为指标比较候选轨迹，兼顾离线评测规模与规划表现。 |
| [Towards learning-based planning: The nuPlan benchmark for real-world autonomous driving](https://doi.org/10.1109/icra57147.2024.10610077) <!-- paper:arxiv-2403-04133 --> | ICRA 2024 | [![GitHub stars](https://img.shields.io/github/stars/motional/nuplan-devkit?style=flat-square&logo=github&label=Stars)](https://github.com/motional/nuplan-devkit) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://www.nuscenes.org/nuplan) | 基于真实驾驶日志构建学习式运动规划基准，提供闭环评测与规划性能指标。 |
| [Construction and Rethinking on Public Service Platform for Autonomous Driving Test](https://transport.chd.edu.cn/article/doi/10.19818/j.cnki.1671-1637.2023.06.001)<br>自动驾驶测试公共服务平台建设与思考 <!-- paper:doi-10-19818-j-cnki-1671-1637-2023-06-001 --> | 交通运输工程学报 2023 | — | 分析自动驾驶测试公共服务平台的功能与建设经验，讨论平台如何支持测试资源组织和评价。 |
<!-- topic-datasets-simulation-closed-loop-and-safety:end -->

<!-- topic-datasets-simulation-datasets-and-perception:start -->

<a name="topic-datasets-simulation-datasets-and-perception"></a>

### Datasets and Perception Benchmarks

| Title | Pub. & Date | Code / Project | TL;DR |
| :--- | :--- | :--- | :--- |
| [**CaRS**: A Causal Intervention Segmentation Framework and Benchmark Dataset for Autonomous Driving under Transitional Weather Conditions](https://openaccess.thecvf.com/content/WACV2026/html/Madhavi_CaRS_A_Causal_Intervention_Segmentation_Framework_and_Benchmark_Dataset_for_WACV_2026_paper.html) <!-- paper:paper-dd07408959ed --> | WACV 2026 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [**DrivingGen**: A Comprehensive Benchmark for Generative Video World Models in Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a940e52cc37f63cd067c52265d1701cd-Abstract-Conference.html) <!-- paper:arxiv-2601-01528 --> | ICLR 2026 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivinggen-bench.github.io/) | 论文构建面向驾驶研究的数据集或评测基准。 |
| [**EventDrive**: Event Cameras for Vision-Language Driving Intelligence](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_EventDrive_Event_Cameras_for_Vision-Language_Driving_Intelligence_CVPR_2026_paper.html) <!-- paper:paper-9fe7b63aba97 --> | CVPR 2026 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [**GWMDriveVLA**: A Comprehensive Benchmark for Driving Vision-Language-Action Models](https://arxiv.org/abs/2611.40897) <!-- paper:arxiv-2611-40897 --> | arXiv 2026 | — | 论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。 |
| [**HABIT**: Human Action Benchmark for Interactive Traffic in CARLA](https://openaccess.thecvf.com/content/WACV2026/html/Ramesh_HABIT_Human_Action_Benchmark_for_Interactive_Traffic_in_CARLA_WACV_2026_paper.html) <!-- paper:arxiv-2511-19109 --> | WACV 2026 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [**PanoBench**: A Panoptic Occupancy Prediction Benchmark for Autonomous Driving](https://arxiv.org/abs/2610.23537) <!-- paper:arxiv-2610-23537 --> | arXiv 2026 | [![GitHub stars](https://img.shields.io/github/stars/fengyi233/PanoBench?style=flat-square&logo=github&label=Stars)](https://github.com/fengyi233/PanoBench) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://mias.group/PanoBench/) | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及时空占据表示。 |
| [**ReactBench-AD**: Do Driving VLAs and World-Action Models React to Imminent Hazards in Their Path?](https://arxiv.org/abs/2611.20011) <!-- paper:arxiv-2611-20011 --> | arXiv 2026 | — | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及视觉语言动作建模、反事实场景。 |
| [**ReactSim-Bench**: Benchmarking Reactive Behavior World Model Simulation in Autonomous Driving](https://arxiv.org/abs/2606.14058) <!-- paper:arxiv-2606-14058 --> | arXiv 2026 | — | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及扩散模型、注意力或 Transformer。 |
| [**V2U4Real**: A Real-world Large-scale Dataset for Vehicle-to-UAV Cooperative Perception](https://openaccess.thecvf.com/content/CVPR2026/html/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.html) <!-- paper:arxiv-2603-25275 --> | CVPR 2026 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [**VehDyn**: A Driving World Model Benchmark for Vehicle Dynamics](https://arxiv.org/abs/2609.33264) <!-- paper:arxiv-2609-33264 --> | arXiv 2026 | — | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及层级或多尺度建模。 |
| [**WorkZone3D**: A Multimodal Dataset for 3D Work Zone Perception in Autonomous Driving](https://openaccess.thecvf.com/content/WACV2026/html/Sural_WorkZone3D_A_Multimodal_Dataset_for_3D_Work_Zone_Perception_in_WACV_2026_paper.html) <!-- paper:paper-cf8295217b40 --> | WACV 2026 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [Advancing Off-Road Autonomous Driving: The Large-Scale ORAD-3D Dataset and Comprehensive Benchmarks](https://arxiv.org/abs/2510.16500) <!-- paper:arxiv-2510-16500 --> | arXiv 2025 | [![GitHub stars](https://img.shields.io/github/stars/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD?style=flat-square&logo=github&label=Stars)](https://github.com/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD) | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及视觉语言建模。 |
| [Fine-Grained Evaluation of Large Vision-Language Models in Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Fine-Grained_Evaluation_of_Large_Vision-Language_Models_in_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:arxiv-2503-21505 --> | ICCV 2025 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [**MIPD**: A Multi-Sensory Interactive Perception Dataset for Embodied Intelligent Driving](https://doi.org/10.1109/tits.2025.3593298) <!-- paper:doi-10-1109-tits-2025-3593298 --> | IEEE T-ITS 2025 | [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://github.com/BUCT-IUSRC/Dataset__MIPD) | 建立面向具身智能驾驶的多感官交互感知数据集，为研究车辆与真实环境的交互提供观测。 |
| [**MUSES**: The Multi-sensor Semantic Perception Dataset for Driving Under Uncertainty](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7626_ECCV_2024_paper.php) <!-- paper:arxiv-2401-12761 --> | ECCV 2025 | [![GitHub stars](https://img.shields.io/github/stars/timbroed/MUSES?style=flat-square&logo=github&label=Stars)](https://github.com/timbroed/MUSES) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://muses.ethz.ch/) | 提供带语义标注的多传感器数据集，用于评测恶劣天气及传感器不确定性下的驾驶感知。 |
| [**OmniDrive**: A Holistic Vision-Language Dataset for Autonomous Driving with Counterfactual Reasoning](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_OmniDrive_A_Holistic_Vision-Language_Dataset_for_Autonomous_Driving_with_Counterfactual_CVPR_2025_paper.html) <!-- paper:omnidrive --> | CVPR 2025 | [![GitHub stars](https://img.shields.io/github/stars/NVlabs/OmniDrive?style=flat-square&logo=github&label=Stars)](https://github.com/NVlabs/OmniDrive) | 为 3D 驾驶任务构建带反事实推理的视觉语言数据集，将感知、空间定位、场景推理与规划放进同一评估框架。 |
| [**OpenLKA**: An Open Dataset of Lane Keeping Assist from Production Vehicles Under Real-World Driving Conditions](https://doi.org/10.1109/itsc60802.2025.11423194) <!-- paper:doi-10-1109-itsc60802-2025-11423194 --> | ITSC 2025 | [![GitHub stars](https://img.shields.io/github/stars/OpenLKA/OpenLKA?style=flat-square&logo=github&label=Stars)](https://github.com/OpenLKA/OpenLKA) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://wangyuhang-cmd.github.io/openlka/) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://openlka.github.io/) | 从量产车真实道路运行中采集车道保持辅助数据，支持对车道保持行为和系统性能的分析。 |
| [Scaling Up Occupancy-centric Driving Scene Generation: Dataset and Method](https://arxiv.org/abs/2510.22973) <!-- paper:arxiv-2510-22973 --> | arXiv 2025 | — | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及点云表示、时空建模。 |
| [**TAD-E2E**: A Large-scale End-to-end Autonomous Driving Dataset](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_TAD-E2E_A_Large-scale_End-to-end_Autonomous_Driving_Dataset_ICCV_2025_paper.html) <!-- paper:paper-44aa3a8d6a07 --> | ICCV 2025 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [**UniOcc**: A Unified Benchmark for Occupancy Forecasting and Prediction in Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_UniOcc_A_Unified_Benchmark_for_Occupancy_Forecasting_and_Prediction_in_ICCV_2025_paper.html) <!-- paper:arxiv-2503-24381 --> | ICCV 2025 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://uniocc.github.io/) | 论文构建面向驾驶研究的数据集或评测基准。 |
| [Unraveling the Effects of Synthetic Data on End-to-End Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Ge_Unraveling_the_Effects_of_Synthetic_Data_on_End-to-End_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:arxiv-2503-18108 --> | ICCV 2025 | — | 论文研究驾驶数据、仿真或评测条件，主要方法是构建数据资源、仿真环境或评测协议。 |
| [A road surface reconstruction dataset for autonomous driving](https://www.nature.com/articles/s41597-024-03261-9) <!-- paper:doi-10-1038-s41597-024-03261-9 --> | Scientific Data 2024 | [![GitHub stars](https://img.shields.io/github/stars/ztsrxh/RSRD_dev_toolkit?style=flat-square&logo=github&label=Stars)](https://github.com/ztsrxh/RSRD_dev_toolkit) [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://thu-rsxd.com/rsrd/) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://thu-rsxd.com/dxhdiefb/) | 提供面向道路表面重建的多模态、高精度数据，支持基于视觉或点云的路面几何研究。 |
| [**Cam4DOcc**: Benchmark for Camera-Only 4D Occupancy Forecasting in Autonomous Driving Applications](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_Cam4DOcc_Benchmark_for_Camera-Only_4D_Occupancy_Forecasting_in_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2311-17663 --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/haomo-ai/Cam4DOcc?style=flat-square&logo=github&label=Stars)](https://github.com/haomo-ai/Cam4DOcc) | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及点云表示、时空占据表示。 |
| [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://proceedings.neurips.cc/paper_files/paper/2024/hash/178f4666a84ecdd61e3b85145ed56484-Abstract-Datasets_and_Benchmarks_Track.html) <!-- paper:arxiv-2410-10738 --> | NeurIPS 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://drivingdojo.github.io/) | DrivingDojo 面向交互式驾驶世界模型构建视频数据集，强调复杂交通参与者的互动与跨帧演化，提供研究世界模型交互能力所需的训练与评测数据。 |
| [Holistic Autonomous Driving Understanding by Bird's-Eye-View Injected Multi-Modal Large Models](https://openaccess.thecvf.com/content/CVPR2024/html/Ding_Holistic_Autonomous_Driving_Understanding_by_Birds-Eye-View_Injected_Multi-Modal_Large_Models_CVPR_2024_paper.html) <!-- paper:arxiv-2401-00988 --> | CVPR 2024 | — | 论文将鸟瞰视角信息注入多模态大模型，并构建 NuInstruct 多视角视频问答数据，让模型学习综合空间、时间与自车状态理解驾驶场景。 |
| [Interaction of Autonomous and Manually Controlled Vehicles Multiscenario Vehicle Interaction Dataset](https://research.jku.at/en/publications/interaction-of-autonomous-and-manually-controlled-vehicles-multis/) <!-- paper:doi-10-1109-mits-2024-3378114 --> | IEEE Intelligent Transportation Systems Magazine 2024 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://www.jku.at/intelligent-transport-systems/forschung/gefoerderte-forschungsprojekte/iamcv/) | 提供自动驾驶车辆与人工驾驶车辆在多个场景中的交互数据，用于分析混合交通行为。 |
| [**LaMPilot**: An Open Benchmark Dataset for Autonomous Driving with Language Model Programs](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_LaMPilot_An_Open_Benchmark_Dataset_for_Autonomous_Driving_with_Language_CVPR_2024_paper.html) <!-- paper:lampilot --> | CVPR 2024 | [![GitHub stars](https://img.shields.io/github/stars/PurdueDigitalTwin/LaMPilot?style=flat-square&logo=github&label=Stars)](https://github.com/PurdueDigitalTwin/LaMPilot) | 从驾驶者的自然语言指令生成调用预定义驾驶原语的程序，并提出 LaMPilot-Bench 量化评估指令执行。 |
| [**LingoQA**: Visual Question Answering for Autonomous Driving](https://doi.org/10.1007/978-3-031-72980-5_15) <!-- paper:lingoqa --> | ECCV 2024 | [![GitHub stars](https://img.shields.io/github/stars/wayveai/LingoQA?style=flat-square&logo=github&label=Stars)](https://github.com/wayveai/LingoQA) | 为驾驶短视频构建多类型视觉问答和基线，用于衡量模型是否准确理解场景。 |
| [**Reason2Drive**: Towards Interpretable and Chain-based Reasoning for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3786_ECCV_2024_paper.php) <!-- paper:arxiv-2312-03661 --> | ECCV 2024 | — | Reason2Drive 用驾驶视频与文本构建分步推理评测，通过对象级场景线索增强视觉语言模型，并提出面向推理链的评价指标。 |
| [Natural-language-driven Simulation Benchmark and Copilot for Efficient Production of Object Interactions in Virtual Road Scenes](https://arxiv.org/abs/2312.04008) <!-- paper:arxiv-2312-04008 --> | arXiv 2023 | — | 论文构建面向驾驶研究的数据集或评测基准，摘要涉及自然语言指令。 |
| [**NuScenes-MQA**: Integrated Evaluation of Captions and QA for Autonomous Driving Datasets using Markup Annotations](https://arxiv.org/abs/2312.06352) <!-- paper:arxiv-2312-06352 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/turingmotors/NuScenes-MQA?style=flat-square&logo=github&label=Stars)](https://github.com/turingmotors/NuScenes-MQA) | 论文研究驾驶场景中的语言理解、解释或问答，摘要涉及视觉语言建模。 |
| [**NuScenes-QA**: A Multi-modal Visual Question Answering Benchmark for Autonomous Driving Scenario](https://arxiv.org/abs/2305.14836) <!-- paper:arxiv-2305-14836 --> | arXiv 2023 | — | NuScenes-QA 将自动驾驶场景中的多模态观测与自然语言问题配对，覆盖对象、数量、状态及比较等问答，并提供相关基线。 |
| [**Rank2Tell**: A Multimodal Driving Dataset for Joint Importance Ranking and Reasoning](https://arxiv.org/abs/2309.06597) <!-- paper:arxiv-2309-06597 --> | arXiv 2023 | [![Website](https://img.shields.io/badge/Website-28759b?style=flat-square)](https://usa.honda-ri.com/rank2tell) | Rank2Tell 为道路场景中的多个对象标注重要性排序及自然语言理由，结合图像、点云与自车视角，为重要目标识别与解释提供共同基准。 |
| [Referring Multi-Object Tracking](https://arxiv.org/abs/2303.03366) <!-- paper:arxiv-2303-03366 --> | arXiv 2023 | [![GitHub stars](https://img.shields.io/github/stars/wudongming97/RMOT?style=flat-square&logo=github&label=Stars)](https://github.com/wudongming97/RMOT) | 论文将自然语言指代引入多目标跟踪，让模型在连续驾驶画面中跟踪符合描述的多个目标，并在 KITTI 上构建了带语言表达的 Refer-KITTI 基准。 |
| [**NuPlan**: A closed-loop ML-based planning benchmark for autonomous vehicles](https://arxiv.org/abs/2106.11810) <!-- paper:arxiv-2106-11810 --> | arXiv 2021 | [![GitHub stars](https://img.shields.io/github/stars/motional/nuplan-devkit?style=flat-square&logo=github&label=Stars)](https://github.com/motional/nuplan-devkit) | nuPlan 提供真实驾驶数据、交通智能体和规划指标，用于在闭环环境中反复评估车辆的长期规划策略。 |
| [nuScenes: A Multimodal Dataset for Autonomous Driving](https://openaccess.thecvf.com/content_CVPR_2020/html/Caesar_nuScenes_A_Multimodal_Dataset_for_Autonomous_Driving_CVPR_2020_paper.html) <!-- paper:arxiv-1903-11027 --> | CVPR 2020 | [![GitHub stars](https://img.shields.io/github/stars/nutonomy/nuscenes-devkit?style=flat-square&logo=github&label=Stars)](https://github.com/nutonomy/nuscenes-devkit) [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://www.nuscenes.org/nuscenes) | 提供包含相机、雷达和激光雷达的多模态实车数据和三维标注，用于自动驾驶检测与跟踪评测。 |
| [**DADA-2000**: Can Driving Accident be Predicted by Driver Attention? Analyzed by A Benchmark](https://arxiv.org/abs/1904.12634) <!-- paper:arxiv-1904-12634 --> | arXiv 2019 | — | DADA-2000 同时标注交通事故视频和驾驶员注意线索，用于研究事故发生前后驾驶者关注哪些道路对象以及这些线索能否辅助风险预测。 |
| [Are we ready for autonomous driving? The KITTI vision benchmark suite](https://publikationen.bibliothek.kit.edu/en/1000034452) <!-- paper:doi-10-1109-cvpr-2012-6248074 --> | CVPR 2012 | [![Data](https://img.shields.io/badge/Data-4b7663?style=flat-square)](https://www.cvlibs.net/datasets/kitti/) | 提供基于实车采集的视觉和激光雷达数据及标准化评测任务，为自动驾驶视觉算法提供公开基准。 |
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
