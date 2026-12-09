# Awesome Physical AI for Autonomous Driving

自动驾驶与物理 AI 学术资源库

A curated research catalog spanning vehicle dynamics, physically grounded learning, driving world models, planning and control, and closed-loop evaluation. Entries are grouped by their primary research contribution. Author lists, Chinese summaries and verification sources are available in the [structured catalog](data/papers.json).

<!-- stats:start -->
[![GitHub stars](https://img.shields.io/github/stars/13823659884/Awesome-Physical-AI-for-Autonomous-Driving?style=flat)](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/stargazers) [![Papers and resources: 501](https://img.shields.io/badge/Records-501-blue)](data/papers.json) ![Last updated: 2026-12-09](https://img.shields.io/badge/Updated-2026--12--09-informational) [![GitHub Actions status](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml/badge.svg)](https://github.com/13823659884/Awesome-Physical-AI-for-Autonomous-Driving/actions/workflows/collect-papers.yml)
<!-- stats:end -->

## Evolution of Autonomous Driving and Physical AI

<p align="center">
  <a href="assets/figures/automated-driving-evolution-original.png">
    <img src="assets/figures/automated-driving-evolution-light.png" width="1050" alt="Timeline of modular, end-to-end, vision–language–action, world-model and Physical AI research in autonomous driving">
  </a>
</p>

*Representative milestones in autonomous driving and Physical AI, showing parallel and intersecting research trajectories. Figure supplied by the authors of a review manuscript under revision.*

## Contents

<!-- toc:start -->
- [Surveys and Foundations](#category-surveys-foundations) (30)
- [Autonomous Driving Paradigms](#category-driving-paradigms) (102)
- [Vehicle State Estimation and Dynamics](#category-vehicle-dynamics) (4)
- [Physics-Informed and Hybrid Learning](#category-physics-informed) (8)
- [World Models for Autonomous Driving](#category-world-model) (269)
- [Planning, Decision-Making and Control](#category-planning-control) (28)
- [Closed-Loop Learning and Adaptation](#category-adaptation) (6)
- [Datasets, Simulation and Benchmarks](#category-datasets-simulation) (54)
<!-- toc:end -->

- [Evolution of Autonomous Driving and Physical AI](#evolution-of-autonomous-driving-and-physical-ai)
- [Open-Source Projects and Research Resources](#open-source-projects-and-research-resources)
- [Contributing and Updates](#contributing-and-updates)

<!-- catalog:start -->

<!-- category-info-surveys-foundations:start -->

<a name="category-surveys-foundations"></a>

## Surveys and Foundations

Driving systems, embodied and physical AI, world-model surveys and foundational methods.

<!-- category-info-surveys-foundations:end -->

<!-- category-surveys-foundations:start -->
<!-- year:2026 -->

<a name="surveys-foundations-2026"></a>

### 2026

- **A Tutorial on World Models and Physical AI** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.12783) <!-- paper:arxiv-2606-12783 -->
  <!-- /paper:arxiv-2606-12783 -->
- **BirdDreams: Joint Perspective and BEV Video Generation for a Plausible, Reactive Driving World Model** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.14815) · [Project](https://research.nvidia.com/labs/sil/projects/birddreams/) <!-- paper:arxiv-2611-14815 -->
  <!-- /paper:arxiv-2611-14815 -->
- **Comprehensive Overview and Comparative Assessment of Model-Based Methods for Vehicle State Estimation** · *Reports in Mechanical Engineering, 2026* · [Paper](https://doi.org/10.31181/rme497) <!-- paper:doi-10-31181-rme497 -->
  <!-- /paper:doi-10-31181-rme497 -->
- **World Models for Embodied Intelligence: From Plausible to Controllable to Actionable** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.16697) · [Project](https://3dagentworld.github.io/EmbodiedWM/) <!-- paper:arxiv-2609-16697 -->
  <!-- /paper:arxiv-2609-16697 -->
- **Contingency Planning for Safety-Critical Autonomous Vehicles: A Review and Perspectives** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2601.14880) <!-- paper:arxiv-2601-14880 -->
  <!-- /paper:arxiv-2601-14880 -->

<!-- year:2025 -->

<a name="surveys-foundations-2025"></a>

### 2025

- **A Comprehensive Survey on World Models for Embodied AI** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.16732) <!-- paper:arxiv-2510-16732 -->
  <!-- /paper:arxiv-2510-16732 -->
- **A Survey of World Models for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2501.11260) <!-- paper:arxiv-2501-11260 -->
  <!-- /paper:arxiv-2501-11260 -->
- **Aligning Cyber Space With Physical World: A Comprehensive Survey on Embodied AI** · *IEEE/ASME Transactions on Mechatronics, 2025* · [Paper](https://doi.org/10.1109/tmech.2025.3574943) <!-- paper:doi-10-1109-tmech-2025-3574943 -->
  <!-- /paper:doi-10-1109-tmech-2025-3574943 -->
- **From 2D to 3D Cognition: A Brief Survey of General World Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2506.20134) <!-- paper:arxiv-2506-20134 -->
  <!-- /paper:arxiv-2506-20134 -->
- **KalmanFormer: using transformer to model the Kalman Gain in Kalman Filters** · *Frontiers in Neurorobotics, 2025* · [Paper](https://doi.org/10.3389/fnbot.2024.1460255) <!-- paper:doi-10-3389-fnbot-2024-1460255 -->
  <!-- /paper:doi-10-3389-fnbot-2024-1460255 -->
- **Testing and Verification of Connected and Autonomous Vehicles: A Review** · *Electronics, 2025* · [Paper](https://doi.org/10.3390/electronics14030600) <!-- paper:doi-10-3390-electronics14030600 -->
  <!-- /paper:doi-10-3390-electronics14030600 -->
- **The Role of World Models in Shaping Autonomous Driving: A Comprehensive Survey** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2502.10498) · [Project](https://github.com/LMD0311/Awesome-World-Model) <!-- paper:driving-world-model-survey -->
  <!-- /paper:driving-world-model-survey -->
- **The Safety Challenge of World Models for Embodied AI Agents: A Review** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.05865) <!-- paper:arxiv-2510-05865 -->
  <!-- /paper:arxiv-2510-05865 -->

<!-- year:2024 -->

<a name="surveys-foundations-2024"></a>

### 2024

- **A review on estimation of vehicle tyre-road friction** · *International Journal of Heavy Vehicle Systems, 2024* · [Paper](https://doi.org/10.1504/ijhvs.2024.136242) <!-- paper:doi-10-1504-ijhvs-2024-136242 -->
  <!-- /paper:doi-10-1504-ijhvs-2024-136242 -->
- **A Survey for Foundation Models in Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2402.01105) <!-- paper:arxiv-2402-01105 -->
  <!-- /paper:arxiv-2402-01105 -->
- **Choose Your Simulator Wisely: A Review on Open-source Simulators for Autonomous Driving** · *IEEE T-IV, 2024* · [Paper](https://arxiv.org/abs/2311.11056) <!-- paper:arxiv-2311-11056 -->
  <!-- /paper:arxiv-2311-11056 -->
- **End-to-End Autonomous Driving: Challenges and Frontiers** · *IEEE Transactions on Pattern Analysis and Machine Intelligence, 2024* · [Paper](https://doi.org/10.1109/tpami.2024.3435937) <!-- paper:doi-10-1109-tpami-2024-3435937 -->
  <!-- /paper:doi-10-1109-tpami-2024-3435937 -->
- **Exploring the Interplay Between Video Generation and World Models in Autonomous Driving: A Survey** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2411.02914) <!-- paper:arxiv-2411-02914 -->
  <!-- /paper:arxiv-2411-02914 -->
- **Is Sora a World Simulator? A Comprehensive Survey on General World Models and Beyond** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2405.03520) <!-- paper:arxiv-2405-03520 -->
  <!-- /paper:arxiv-2405-03520 -->
- **Understanding World or Predicting Future? A Comprehensive Survey of World Models** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2411.14499) <!-- paper:arxiv-2411-14499 -->
  <!-- /paper:arxiv-2411-14499 -->
- **World Models for Autonomous Driving: An Initial Survey** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2403.02622) <!-- paper:arxiv-2403-02622 -->
  <!-- /paper:arxiv-2403-02622 -->

<!-- year:2023 -->

<a name="surveys-foundations-2023"></a>

### 2023

- **A Survey on Multimodal Large Language Models for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.12320) <!-- paper:arxiv-2311-12320 -->
  <!-- /paper:arxiv-2311-12320 -->
- **LLM4Drive: A Survey of Large Language Models for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.01043) · [Project](https://github.com/Thinklab-SJTU/Awesome-LLM4AD) <!-- paper:llm4drive -->
  <!-- /paper:llm4drive -->
- **Vision Language Models in Autonomous Driving: A Survey and Outlook** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.14414) <!-- paper:arxiv-2310-14414 -->
  <!-- /paper:arxiv-2310-14414 -->

<!-- year:2022 -->

<a name="surveys-foundations-2022"></a>

### 2022

- **Getting to Know Autonomous Vehicles** · *NVIDIA Technical Blog, 2022* · [Paper](https://developer.nvidia.com/blog/getting-to-know-autonomous-vehicles/) <!-- paper:nvidia-getting-to-know-autonomous-vehicles -->
  <!-- /paper:nvidia-getting-to-know-autonomous-vehicles -->

<!-- year:2021 -->

<a name="surveys-foundations-2021"></a>

### 2021

- **Physics-informed machine learning** · *Nature Reviews Physics, 2021* · [Paper](https://doi.org/10.1038/s42254-021-00314-5) <!-- paper:doi-10-1038-s42254-021-00314-5 -->
  <!-- /paper:doi-10-1038-s42254-021-00314-5 -->

<!-- year:2020 -->

<a name="surveys-foundations-2020"></a>

### 2020

- **A Survey of Autonomous Driving: Common Practices and Emerging Technologies** · *IEEE Access, 2020* · [Paper](https://ieeexplore.ieee.org/document/9046805) <!-- paper:doi-10-1109-access-2020-2983149 -->
  <!-- /paper:doi-10-1109-access-2020-2983149 -->

<!-- year:2016 -->

<a name="surveys-foundations-2016"></a>

### 2016

- **A Review of Motion Planning Techniques for Automated Vehicles** · *IEEE Transactions on Intelligent Transportation Systems, 2016* · [Paper](https://doi.org/10.1109/tits.2015.2498841) <!-- paper:doi-10-1109-tits-2015-2498841 -->
  <!-- /paper:doi-10-1109-tits-2015-2498841 -->
- **A Survey of Motion Planning and Control Techniques for Self-Driving Urban Vehicles** · *IEEE Transactions on Intelligent Vehicles, 2016* · [Paper](https://doi.org/10.1109/tiv.2016.2578706) <!-- paper:doi-10-1109-tiv-2016-2578706 -->
  <!-- /paper:doi-10-1109-tiv-2016-2578706 -->

<!-- year:2012 -->

<a name="surveys-foundations-2012"></a>

### 2012

- **Vehicle Dynamics and Control** · *Springer, 2012* · [Paper](https://link.springer.com/book/10.1007/978-1-4614-1433-9) <!-- paper:doi-10-1007-978-1-4614-1433-9 -->
  <!-- /paper:doi-10-1007-978-1-4614-1433-9 -->
<!-- category-surveys-foundations:end -->


<!-- category-info-driving-paradigms:start -->

<a name="category-driving-paradigms"></a>
<a name="category-knowledge-driven"></a>

## Autonomous Driving Paradigms

Modular and end-to-end systems, knowledge-driven driving, vision–language–action and hybrid architectures.

<!-- category-info-driving-paradigms:end -->

<!-- category-driving-paradigms:start -->
<!-- year:2026 -->

<a name="driving-paradigms-2026"></a>

### 2026

- **AD-E2E-JEPA: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.34085) · [Code](https://github.com/HaoranZhuExplorer/AD-E2E-JEPA) <!-- paper:arxiv-2609-34085 -->
  <!-- /paper:arxiv-2609-34085 -->
- **AutoMoT: A Unified Vision-Language-Action Model with Asynchronous Mixture -of-Transformers for End-to-End Autonomous Driving** · *ICML, 2026* · [Paper](https://proceedings.mlr.press/v306/huang26cb.html) · [Code](https://github.com/OscarHuangWind/AutoMoT) <!-- paper:paper-3571116a062c -->
  <!-- /paper:paper-3571116a062c -->
- **CodeWAM: A Code World Action Model for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.32483) <!-- paper:arxiv-2611-32483 -->
  <!-- /paper:arxiv-2611-32483 -->
- **Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Drive_My_Way_Preference_Alignment_of_Vision-Language-Action_Model_for_Personalized_CVPR_2026_paper.html) <!-- paper:arxiv-2603-25740 -->
  <!-- /paper:arxiv-2603-25740 -->
- **Drive-JEPA: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2601.22032) <!-- paper:arxiv-2601-22032 -->
  <!-- /paper:arxiv-2601-22032 -->
- **DriveVLA-M0: Failure-Aware Memory Augmentation for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.10413) · [Code](https://github.com/ZebinX/DriveVLA-M0) <!-- paper:arxiv-2608-10413 -->
  <!-- /paper:arxiv-2608-10413 -->
- **DynVLA: Learning World Dynamics for Action Reasoning in Autonomous Driving** · *ICML, 2026* · [Paper](https://proceedings.mlr.press/v306/shang26f.html) · [Project](https://yaoyao-jpg.github.io/dynvla) <!-- paper:arxiv-2603-11041 -->
  <!-- /paper:arxiv-2603-11041 -->
- **KnowVal: A Knowledge-Augmented and Value-Guided Autonomous Driving System** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_KnowVal_A_Knowledge-Augmented_and_Value-Guided_Autonomous_Driving_System_CVPR_2026_paper.html) <!-- paper:knowval -->
  <!-- /paper:knowval -->
- **Latent-WAM++: Shaping World and Action Representations for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.10632) <!-- paper:arxiv-2611-10632 -->
  <!-- /paper:arxiv-2611-10632 -->
- **Latent-WAM: Latent World Action Modeling for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.24581) · [Code](https://github.com/yukki555/Latent-WAM) <!-- paper:arxiv-2603-24581 -->
  <!-- /paper:arxiv-2603-24581 -->
- **Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2612.02720) <!-- paper:arxiv-2612-02720 -->
  <!-- /paper:arxiv-2612-02720 -->
- **LWDrive: Layer-Wise World-Model-Guided Vision-Language Model Planning for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.29879) <!-- paper:arxiv-2606-29879 -->
  <!-- /paper:arxiv-2606-29879 -->
- **ManeuverFlow: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.13409) · [Code](https://github.com/wyh-autonomy/maneuverflow) <!-- paper:arxiv-2610-13409 -->
  <!-- /paper:arxiv-2610-13409 -->
- **OpenDriveVLA: Towards End-to-end Autonomous Driving with Large Vision Language Action Model** · *AAAI, 2026* · [Paper](https://arxiv.org/abs/2503.23463) · [Code](https://github.com/DriveVLA/OpenDriveVLA) · [Project](https://drivevla.github.io/) <!-- paper:opendrivevla -->
  <!-- /paper:opendrivevla -->
- **PlanWAM: Planning-Shaped Future Representations for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.11382) <!-- paper:arxiv-2610-11382 -->
  <!-- /paper:arxiv-2610-11382 -->
- **RiSE-Drive: Risk-Sensitive Long-Horizon Candidate Evaluation for End-to-End Autonomous Driving** · *ACM MM, 2026* · [Paper](https://arxiv.org/abs/2611.13790) <!-- paper:arxiv-2611-13790 -->
  <!-- /paper:arxiv-2611-13790 -->
- **RoXDrive: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.36851) <!-- paper:arxiv-2609-36851 -->
  <!-- /paper:arxiv-2609-36851 -->
- **SAMoE-VLA: A Scene Adaptive Mixture-of-Experts Vision-Language-Action Model for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.08113) <!-- paper:arxiv-2603-08113 -->
  <!-- /paper:arxiv-2603-08113 -->
- **SimWAM: A Simple World Action Model for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.07468) · [Code](https://github.com/H-EmbodVis/SimWAM) <!-- paper:arxiv-2608-07468 -->
  <!-- /paper:arxiv-2608-07468 -->
- **SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_SpaceDrive_Infusing_Spatial_Awareness_into_VLM-based_Autonomous_Driving_CVPR_2026_paper.html) · [Code](https://github.com/zhenghao2519/SpaceDrive) <!-- paper:arxiv-2512-10719 -->
  <!-- /paper:arxiv-2512-10719 -->
- **Spatial Retrieval Augmented Autonomous Driving** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jia_Spatial_Retrieval_Augmented_Autonomous_Driving_CVPR_2026_paper.html) · [Code](https://github.com/SpatialRetrievalAD/End2End-Planning) <!-- paper:spatial-rag-driving -->
  <!-- /paper:spatial-rag-driving -->
- **SV-WAM: An Efficient Surround-View World-Action Model for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.03602) · [Project](https://jinyangwang427.github.io/SV-WAM/) <!-- paper:arxiv-2609-03602 -->
  <!-- /paper:arxiv-2609-03602 -->
- **Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.25734) · [Project](https://wj-cv.github.io/LECDrive/) <!-- paper:arxiv-2610-25734 -->
  <!-- /paper:arxiv-2610-25734 -->
- **Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2612.01806) <!-- paper:arxiv-2612-01806 -->
  <!-- /paper:arxiv-2612-01806 -->
- **V2X-WAM: A Cooperative World Action Model for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.37098) <!-- paper:arxiv-2609-37098 -->
  <!-- /paper:arxiv-2609-37098 -->
- **VGGDrive: Empowering Vision-Language Models with Cross-View Geometric Grounding for Autonomous Driving** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_VGGDrive_Empowering_Vision-Language_Models_with_Cross-View_Geometric_Grounding_for_Autonomous_CVPR_2026_paper.html) <!-- paper:arxiv-2602-20794 -->
  <!-- /paper:arxiv-2602-20794 -->
- **VGGT-VLA-World: Intent-Conditioned 3D World Evolution for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.11161) <!-- paper:arxiv-2610-11161 -->
  <!-- /paper:arxiv-2610-11161 -->
- **VLMs Guided Interpretable Decision Making in Autonomous Driving** · *WACV, 2026* · [Paper](https://openaccess.thecvf.com/content/WACV2026/html/Hu_VLMs_Guided_Interpretable_Decision_Making_in_Autonomous_Driving_WACV_2026_paper.html) <!-- paper:arxiv-2511-13881 -->
  <!-- /paper:arxiv-2511-13881 -->
- **WCog-VLA: A Dual-Level World-Cognitive Vision-Language-Action Model for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.08375) <!-- paper:arxiv-2607-08375 -->
  <!-- /paper:arxiv-2607-08375 -->
- **CoDriveD2T: A Decision-to-Trajectory Grounding Framework for LLM-Based Cooperative Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2612.09397) <!-- paper:arxiv-2612-09397 -->
  <!-- /paper:arxiv-2612-09397 -->
- **Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2612.12009) <!-- paper:arxiv-2612-12009 -->
  <!-- /paper:arxiv-2612-12009 -->
- **Percept-WAM: Perception-Enhanced World-Awareness-Action Model for Robust End-to-End Autonomous Driving** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Han_Percept-WAM_Perception-Enhanced_World-Awareness-Action_Model_for_Robust_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:arxiv-2511-19221 -->
  <!-- /paper:arxiv-2511-19221 -->

<!-- year:2025 -->

<a name="driving-paradigms-2025"></a>

### 2025

- **Alpamayo-R1: Bridging Reasoning and Action Prediction for Generalizable Autonomous Driving in the Long Tail** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2511.00088) · [Code](https://github.com/NVlabs/alpamayo) · [Project](https://www.nvidia.com/en-us/solutions/autonomous-vehicles/alpamayo/llm-info/) <!-- paper:alpamayo-r1 -->
  <!-- /paper:alpamayo-r1 -->
- **AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning** · *NeurIPS, 2025* · [Paper](https://doi.org/10.52202/085713-0942) · [Code](https://github.com/ucla-mobility/AutoVLA) <!-- paper:arxiv-2506-13757 -->
  <!-- /paper:arxiv-2506-13757 -->
- **CorrectAD: A Self-Correcting Agentic System to Improve End-to-end Planning in Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2511.13297) <!-- paper:arxiv-2511-13297 -->
  <!-- /paper:arxiv-2511-13297 -->
- **Drive&amp;Gen: Co-Evaluating End-to-End Driving and Video Generation Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.06209) <!-- paper:arxiv-2510-06209 -->
  <!-- /paper:arxiv-2510-06209 -->
- **DriveMLM: Aligning Multi-Modal Large Language Models with Behavioral Planning States for Autonomous Driving** · *Visual Intelligence, 2025* · [Paper](https://arxiv.org/abs/2312.09245) <!-- paper:arxiv-2312-09245 -->
  <!-- /paper:arxiv-2312-09245 -->
- **DriveVLM: The Convergence of Autonomous Driving and Large Vision-Language Models** · *CoRL, 2025* · [Paper](https://proceedings.mlr.press/v270/tian25c.html) · [Project](https://tsinghua-mars-lab.github.io/DriveVLM/) <!-- paper:drivevlm -->
  <!-- /paper:drivevlm -->
- **LORD: Large Models based Opposite Reward Design for Autonomous Driving** · *WACV, 2025* · [Paper](https://openaccess.thecvf.com/content/WACV2025/html/Ye_LORD_Large_Models_Based_Opposite_Reward_Design_for_Autonomous_Driving_WACV_2025_paper.html) <!-- paper:arxiv-2403-18965 -->
  <!-- /paper:arxiv-2403-18965 -->
- **Navigation-Guided Sparse Scene Representation for End-to-End Autonomous Driving** · *ICLR, 2025* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/47cf6de08432fb54ffd6b44fc1260413-Abstract-Conference.html) · [Code](https://github.com/PeidongLi/SSR) <!-- paper:arxiv-2409-18341 -->
  <!-- /paper:arxiv-2409-18341 -->
- **Occ-LLM: Enhancing Autonomous Driving with Occupancy-Based Large Language Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2502.06419) <!-- paper:arxiv-2502-06419 -->
  <!-- /paper:arxiv-2502-06419 -->
- **OmniDrive-R1: Reinforcement-driven Interleaved Multi-modal Chain-of-Thought for Trustworthy Vision-Language Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2512.14044) <!-- paper:omnidrive-r1 -->
  <!-- /paper:omnidrive-r1 -->
- **ReAL-AD: Towards Human-Like Reasoning in End-to-End Autonomous Driving** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_ReAL-AD_Towards_Human-Like_Reasoning_in_End-to-End_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:paper-fe5b1820ca14 -->
  <!-- /paper:paper-fe5b1820ca14 -->
- **TeraSim-World: Worldwide Safety-Critical Data Synthesis for End-to-End Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2509.13164) <!-- paper:arxiv-2509-13164 -->
  <!-- /paper:arxiv-2509-13164 -->
- **UniUGP: Unifying Understanding, Generation, and Planing For End-to-end Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2512.09864) <!-- paper:arxiv-2512-09864 -->
  <!-- /paper:arxiv-2512-09864 -->
- **VLA-MP: A Vision-Language-Action Framework for Multimodal Perception and Physics-Constrained Action Generation in Autonomous Driving** · *Sensors, 2025* · [Paper](https://doi.org/10.3390/s25196163) <!-- paper:doi-10-3390-s25196163 -->
  <!-- /paper:doi-10-3390-s25196163 -->

<!-- year:2024 -->

<a name="driving-paradigms-2024"></a>

### 2024

- **AD-H: Language-guided Autonomous Driving with Hierarchical Agents** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2406.03474) · [Code](https://github.com/zhangzaibin/AD-H) <!-- paper:arxiv-2406-03474 -->
  <!-- /paper:arxiv-2406-03474 -->
- **BEV-TSR: Text-Scene Retrieval in BEV Space for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2401.01065) <!-- paper:arxiv-2401-01065 -->
  <!-- /paper:arxiv-2401-01065 -->
- **Delving into Multi-modal Multi-task Foundation Models for Road Scene Understanding: From Learning Paradigm Perspectives** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2402.02968) <!-- paper:arxiv-2402-02968 -->
  <!-- /paper:arxiv-2402-02968 -->
- **DiLu: A Knowledge-Driven Approach to Autonomous Driving with Large Language Models** · *ICLR, 2024* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/93c936b9e492def9c00782cab79dbc6d-Abstract-Conference.html) · [Code](https://github.com/PJLab-ADG/DiLu) · [Project](https://pjlab-adg.github.io/DiLu/) <!-- paper:dilu -->
  <!-- /paper:dilu -->
- **DME-Driver: Integrating Human Decision Logic and 3D Scene Perception in Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2401.03641) <!-- paper:arxiv-2401-03641 -->
  <!-- /paper:arxiv-2401-03641 -->
- **DriveGenVLM: Real-world Video Generation for Vision Language Model based Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2408.16647) <!-- paper:arxiv-2408-16647 -->
  <!-- /paper:arxiv-2408-16647 -->
- **DriveGPT4: Interpretable End-to-end Autonomous Driving via Large Language Model** · *IEEE Robotics and Automation Letters, 2024* · [Paper](https://arxiv.org/abs/2310.01412) · [Project](https://tonyxuqaq.github.io/projects/DriveGPT4/) <!-- paper:drivegpt4 -->
  <!-- /paper:drivegpt4 -->
- **DriveLM: Driving with Graph Visual Question Answering** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6870_ECCV_2024_paper.php) · [Code](https://github.com/OpenDriveLab/DriveLM) <!-- paper:drivelm -->
  <!-- /paper:drivelm -->
- **Driving Everywhere with Large Language Model Policy Adaptation** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Li_Driving_Everywhere_with_Large_Language_Model_Policy_Adaptation_CVPR_2024_paper.html) · [Project](https://boyiliee.github.io/llada/) <!-- paper:llada -->
  <!-- /paper:llada -->
- **Driving Style Alignment for LLM-powered Driver Agent** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2403.11368) <!-- paper:arxiv-2403-11368 -->
  <!-- /paper:arxiv-2403-11368 -->
- **Driving through the Concept Gridlock: Unraveling Explainability Bottlenecks in Automated Driving** · *WACV, 2024* · [Paper](https://openaccess.thecvf.com/content/WACV2024/html/Echterhoff_Driving_Through_the_Concept_Gridlock_Unraveling_Explainability_Bottlenecks_in_Automated_WACV_2024_paper.html) <!-- paper:arxiv-2310-16639 -->
  <!-- /paper:arxiv-2310-16639 -->
- **DriVLMe: Enhancing LLM-based Autonomous Driving Agents with Embodied and Social Experiences** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2406.03008) <!-- paper:arxiv-2406-03008 -->
  <!-- /paper:arxiv-2406-03008 -->
- **Editable Scene Simulation for Autonomous Driving via Collaborative LLM-Agents** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Wei_Editable_Scene_Simulation_for_Autonomous_Driving_via_Collaborative_LLM-Agents_CVPR_2024_paper.html) · [Code](https://github.com/yifanlu0227/ChatSim) · [Project](https://yifanlu0227.github.io/ChatSim/) <!-- paper:arxiv-2402-05746 -->
  <!-- /paper:arxiv-2402-05746 -->
- **Embodied Understanding of Driving Scenarios** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7908_ECCV_2024_paper.php) · [Code](https://github.com/OpenDriveLab/ELM) <!-- paper:arxiv-2403-04593 -->
  <!-- /paper:arxiv-2403-04593 -->
- **Forging Vision Foundation Models for Autonomous Driving: Challenges, Methodologies, and Opportunities** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2401.08045) <!-- paper:arxiv-2401-08045 -->
  <!-- /paper:arxiv-2401-08045 -->
- **GPT-4 Enhanced Multimodal Grounding for Autonomous Driving: Leveraging Cross-Modal Attention with Large Language Models** · *Communications in Transportation Research, 2024* · [Paper](https://arxiv.org/abs/2312.03543) <!-- paper:arxiv-2312-03543 -->
  <!-- /paper:arxiv-2312-03543 -->
- **LangProp: A code optimization framework using Large Language Models applied to driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2401.10314) · [Code](https://github.com/shuishida/LangProp) <!-- paper:arxiv-2401-10314 -->
  <!-- /paper:arxiv-2401-10314 -->
- **Large Language Models Powered Context-aware Motion Prediction in Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2403.11057) <!-- paper:arxiv-2403-11057 -->
  <!-- /paper:arxiv-2403-11057 -->
- **LimSim++: A Closed-Loop Platform for Deploying Multimodal LLMs in Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2402.01246) · [Project](https://pjlab-adg.github.io/limsim-plus/) <!-- paper:arxiv-2402-01246 -->
  <!-- /paper:arxiv-2402-01246 -->
- **LMDrive: Closed-Loop End-to-End Driving with Large Language Models** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Shao_LMDrive_Closed-Loop_End-to-End_Driving_with_Large_Language_Models_CVPR_2024_paper.html) · [Code](https://github.com/opendilab/LMDrive) · [Project](https://hao-shao.com/projects/lmdrive.html) <!-- paper:lmdrive -->
  <!-- /paper:lmdrive -->
- **Prompting Multi-Modal Tokens to Enhance End-to-End Autonomous Driving Imitation Learning with LLMs** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2404.04869) <!-- paper:arxiv-2404-04869 -->
  <!-- /paper:arxiv-2404-04869 -->
- **RAG-Driver: Generalisable Driving Explanations with Retrieval-Augmented In-Context Learning in Multi-Modal Large Language Model** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2402.10828) · [Code](https://github.com/YuanJianhao508/RAG-Driver) · [Project](https://yuanjianhao508.github.io/RAG-Driver/) <!-- paper:arxiv-2402-10828 -->
  <!-- /paper:arxiv-2402-10828 -->
- **Tokenize the World into Object-level Knowledge to Address Long-tail Events in Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2407.00959) <!-- paper:arxiv-2407-00959 -->
  <!-- /paper:arxiv-2407-00959 -->
- **Unleashing Generalization of End-to-End Autonomous Driving with Controllable Long Video Generation** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2406.01349) · [Project](https://westlake-autolab.github.io/delphi.github.io/) <!-- paper:arxiv-2406-01349 -->
  <!-- /paper:arxiv-2406-01349 -->
- **VLM-Auto: VLM-based Autonomous Driving Assistant with Human-like Behavior and Understanding for Complex Road Scenes** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2405.05885) · [Code](https://github.com/ZionGo6/VLM-Auto) <!-- paper:arxiv-2405-05885 -->
  <!-- /paper:arxiv-2405-05885 -->
- **VLP: Vision Language Planning for Autonomous Driving** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Pan_VLP_Vision_Language_Planning_for_Autonomous_Driving_CVPR_2024_paper.html) <!-- paper:arxiv-2401-05577 -->
  <!-- /paper:arxiv-2401-05577 -->

<!-- year:2023 -->

<a name="driving-paradigms-2023"></a>

### 2023

- **A Language Agent for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.10813) <!-- paper:arxiv-2311-10813 -->
  <!-- /paper:arxiv-2311-10813 -->
- **ADAPT: Action-aware Driving Caption Transformer** · *ICRA, 2023* · [Paper](https://arxiv.org/abs/2302.00673) · [Code](https://github.com/jxbbb/ADAPT) <!-- paper:adapt -->
  <!-- /paper:adapt -->
- **Addressing Limitations of State-Aware Imitation Learning for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.20650) <!-- paper:arxiv-2310-20650 -->
  <!-- /paper:arxiv-2310-20650 -->
- **Applications of Large Scale Foundation Models for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.12144) <!-- paper:arxiv-2311-12144 -->
  <!-- /paper:arxiv-2311-12144 -->
- **Can you text what is happening? Integrating pre-trained language encoders into trajectory prediction models for autonomous driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.05282) <!-- paper:arxiv-2309-05282 -->
  <!-- /paper:arxiv-2309-05282 -->
- **DRAMA: Joint Risk Localization and Captioning in Driving** · *WACV, 2023* · [Paper](https://openaccess.thecvf.com/content/WACV2023/html/Malla_DRAMA_Joint_Risk_Localization_and_Captioning_in_Driving_WACV_2023_paper.html) <!-- paper:arxiv-2209-10767 -->
  <!-- /paper:arxiv-2209-10767 -->
- **Drive Anywhere: Generalizable End-to-end Autonomous Driving with Multi-modal Foundation Models** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.17642) · [Project](https://drive-anywhere.github.io/) <!-- paper:arxiv-2310-17642 -->
  <!-- /paper:arxiv-2310-17642 -->
- **Drive as You Speak: Enabling Human-Like Interaction with Large Language Models in Autonomous Vehicles** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.10228) <!-- paper:arxiv-2309-10228 -->
  <!-- /paper:arxiv-2309-10228 -->
- **Drive Like a Human: Rethinking Autonomous Driving with Large Language Models** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2307.07162) <!-- paper:arxiv-2307-07162 -->
  <!-- /paper:arxiv-2307-07162 -->
- **Driving with LLMs: Fusing Object-Level Vector Modality for Explainable Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.01957) <!-- paper:arxiv-2310-01957 -->
  <!-- /paper:arxiv-2310-01957 -->
- **Evaluation of Large Language Models for Decision Making in Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2312.06351) <!-- paper:arxiv-2312-06351 -->
  <!-- /paper:arxiv-2312-06351 -->
- **GPT-Driver: Learning to Drive with GPT** · *NeurIPS Workshop, 2023* · [Paper](https://arxiv.org/abs/2310.01415) · [Code](https://github.com/PointsCoder/GPT-Driver) <!-- paper:gpt-driver -->
  <!-- /paper:gpt-driver -->
- **HiLM-D: Enhancing MLLMs with Multi-Scale High-Resolution Details for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.05186) <!-- paper:arxiv-2309-05186 -->
  <!-- /paper:arxiv-2309-05186 -->
- **Human-Centric Autonomous Systems With LLMs for User Command Reasoning** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.08206) <!-- paper:arxiv-2311-08206 -->
  <!-- /paper:arxiv-2311-08206 -->
- **Language Prompt for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.04379) <!-- paper:arxiv-2309-04379 -->
  <!-- /paper:arxiv-2309-04379 -->
- **LanguageMPC: Large Language Models as Decision Makers for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.03026) · [Project](https://sites.google.com/view/llm-mpc) <!-- paper:languagempc -->
  <!-- /paper:languagempc -->
- **LLM-Assist: Enhancing Closed-Loop Planning with Language-Based Reasoning** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2401.00125) · [Project](https://llmassist.github.io/) <!-- paper:arxiv-2401-00125 -->
  <!-- /paper:arxiv-2401-00125 -->
- **On the Road with GPT-4V(ision): Early Explorations of Visual-Language Model on Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.05332) <!-- paper:arxiv-2311-05332 -->
  <!-- /paper:arxiv-2311-05332 -->
- **Personalized Autonomous Driving with Large Language Models: Field Experiments** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2312.09397) <!-- paper:arxiv-2312-09397 -->
  <!-- /paper:arxiv-2312-09397 -->
- **Planning-oriented Autonomous Driving** · *CVPR, 2023* · [Paper](https://openaccess.thecvf.com/content/CVPR2023/html/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.html) · [Code](https://github.com/OpenDriveLab/UniAD) <!-- paper:arxiv-2212-10156 -->
  <!-- /paper:arxiv-2212-10156 -->
- **Prospective Role of Foundation Models in Advancing Autonomous Vehicles** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2405.02288) <!-- paper:arxiv-2405-02288 -->
  <!-- /paper:arxiv-2405-02288 -->
- **Receive, Reason, and React: Drive as You Say with Large Language Models in Autonomous Vehicles** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.08034) <!-- paper:arxiv-2310-08034 -->
  <!-- /paper:arxiv-2310-08034 -->
- **SurrealDriver: Designing LLM-powered Generative Driver Agent Framework based on Human Drivers' Driving-thinking Data** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.13193) <!-- paper:arxiv-2309-13193 -->
  <!-- /paper:arxiv-2309-13193 -->
- **Talk2BEV: Language-enhanced Bird's-eye View Maps for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.02251) · [Code](https://github.com/llmbev/talk2bev) · [Project](https://llmbev.github.io/talk2bev/) <!-- paper:arxiv-2310-02251 -->
  <!-- /paper:arxiv-2310-02251 -->
- **Towards Knowledge-driven Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2312.04316) <!-- paper:arxiv-2312-04316 -->
  <!-- /paper:arxiv-2312-04316 -->
- **VAD: Vectorized Scene Representation for Efficient Autonomous Driving** · *ICCV, 2023* · [Paper](https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_VAD_Vectorized_Scene_Representation_for_Efficient_Autonomous_Driving_ICCV_2023_paper.html) · [Code](https://github.com/hustvl/VAD) <!-- paper:arxiv-2303-12077 -->
  <!-- /paper:arxiv-2303-12077 -->

<!-- year:2019 -->

<a name="driving-paradigms-2019"></a>

### 2019

- **Grounding Human-to-Vehicle Advice for Self-driving Vehicles** · *CVPR, 2019* · [Paper](https://openaccess.thecvf.com/content_CVPR_2019/html/Kim_Grounding_Human-To-Vehicle_Advice_for_Self-Driving_Vehicles_CVPR_2019_paper.html) <!-- paper:arxiv-1911-06978 -->
  <!-- /paper:arxiv-1911-06978 -->
- **Predicting the Driver's Focus of Attention: the DR(eye)VE Project** · *IEEE TPAMI, 2019* · [Paper](https://arxiv.org/abs/1705.03854) <!-- paper:arxiv-1705-03854 -->
  <!-- /paper:arxiv-1705-03854 -->
- **Talk2Car: Taking Control of Your Self-Driving Car** · *EMNLP-IJCNLP, 2019* · [Paper](https://aclanthology.org/D19-1215/) · [Project](https://macchina-ai.cs.kuleuven.be/) <!-- paper:talk2car -->
  <!-- /paper:talk2car -->

<!-- year:2018 -->

<a name="driving-paradigms-2018"></a>

### 2018

- **Textual Explanations for Self-Driving Vehicles** · *ECCV, 2018* · [Paper](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Jinkyu_Kim_Textual_Explanations_for_ECCV_2018_paper.php) · [Code](https://github.com/JinkyuKimUCB/explainable-deep-driving) <!-- paper:arxiv-1807-11546 -->
  <!-- /paper:arxiv-1807-11546 -->
<!-- category-driving-paradigms:end -->


<!-- category-info-vehicle-dynamics:start -->

<a name="category-vehicle-dynamics"></a>

## Vehicle State Estimation and Dynamics

State and parameter estimation, tire–road interaction, friction, stability and vehicle dynamics models.

<!-- category-info-vehicle-dynamics:end -->

<!-- category-vehicle-dynamics:start -->
<!-- year:2024 -->

<a name="vehicle-dynamics-2024"></a>

### 2024

- **Four-Wheeled Vehicle Sideslip Angle Estimation: A Machine Learning-Based Technique for Real-Time Virtual Sensor Development** · *Applied Sciences, 2024* · [Paper](https://doi.org/10.3390/app14031036) <!-- paper:doi-10-3390-app14031036 -->
  <!-- /paper:doi-10-3390-app14031036 -->
- **Road friction coefficient estimation under low longitudinal, lateral and combined excitation** · *Control Engineering Practice, 2024* · [Paper](https://doi.org/10.1016/j.conengprac.2023.105742) <!-- paper:doi-10-1016-j-conengprac-2023-105742 -->
  <!-- /paper:doi-10-1016-j-conengprac-2023-105742 -->
- **基于点云反射特性的前方道路附着系数估计方法研究** · *汽车工程, 2024* · [Paper](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154033084921009086) <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-10-011 -->
  <!-- /paper:doi-10-19562-j-chinasae-qcgc-2024-10-011 -->

<!-- year:2022 -->

<a name="vehicle-dynamics-2022"></a>

### 2022

- **四轮驱动电动汽车质心侧偏角与轮胎侧向力非线性鲁棒融合估计** · *中国机械工程, 2022* · [Paper](https://qikan.cmes.org/zgjxgc/CN/abstract/abstract66142.shtml) <!-- paper:doi-10-3969-j-issn-1004-132x-2022-22-004 -->
  <!-- /paper:doi-10-3969-j-issn-1004-132x-2022-22-004 -->
<!-- category-vehicle-dynamics:end -->


<!-- category-info-physics-informed:start -->

<a name="category-physics-informed"></a>

## Physics-Informed and Hybrid Learning

Physics-informed learning, differentiable dynamics, neural differential equations, Koopman operators and learned residuals.

<!-- category-info-physics-informed:end -->

<!-- category-physics-informed:start -->
<!-- year:2026 -->

<a name="physics-informed-2026"></a>

### 2026

- **Physics-guided online adaptive vehicle dynamics modeling via decoupled residual learning** · *Proceedings of the Institution of Mechanical Engineers, Part D: Journal of Automobile Engineering, 2026* · [Paper](https://doi.org/10.1177/09544070261463672) <!-- paper:doi-10-1177-09544070261463672 -->
  <!-- /paper:doi-10-1177-09544070261463672 -->
- **Physics-informed adaptive deep Koopman operator modeling for autonomous vehicle dynamics** · *Advanced Engineering Informatics, 2026* · [Paper](https://doi.org/10.1016/j.aei.2025.104274) <!-- paper:doi-10-1016-j-aei-2025-104274 -->
  <!-- /paper:doi-10-1016-j-aei-2025-104274 -->

<!-- year:2025 -->

<a name="physics-informed-2025"></a>

### 2025

- **A hybrid physics-data driven approach for vehicle dynamics state estimation** · *Mechanical Systems and Signal Processing, 2025* · [Paper](https://www.sciencedirect.com/science/article/abs/pii/S0888327024011488) <!-- paper:doi-10-1016-j-ymssp-2024-112249 -->
  <!-- /paper:doi-10-1016-j-ymssp-2024-112249 -->
- **Moving-Window Integrated Physics-Data-Based Modeling of Four-Wheel Vehicle Lateral Dynamics** · *Automotive Innovation, 2025* · [Paper](https://doi.org/10.1007/s42154-024-00327-7) <!-- paper:doi-10-1007-s42154-024-00327-7 -->
  <!-- /paper:doi-10-1007-s42154-024-00327-7 -->
- **Uncertainty-Aware Hybrid Machine Learning in Virtual Sensors for Vehicle Sideslip Angle Estimation** · *IEEE IV, 2025* · [Paper](https://doi.org/10.1109/iv64158.2025.11097574) <!-- paper:doi-10-1109-iv64158-2025-11097574 -->
  <!-- /paper:doi-10-1109-iv64158-2025-11097574 -->

<!-- year:2024 -->

<a name="physics-informed-2024"></a>

### 2024

- **Deep Dynamics: Vehicle Dynamics Modeling With a Physics-Constrained Neural Network for Autonomous Racing** · *IEEE Robotics and Automation Letters, 2024* · [Paper](https://doi.org/10.1109/lra.2024.3388847) · [Code](https://github.com/linklab-uva/deep-dynamics) <!-- paper:arxiv-2312-04374 -->
  <!-- /paper:arxiv-2312-04374 -->
- **EV-PINN: A Physics-Informed Neural Network for Predicting Electric Vehicle Dynamics** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2411.14691) <!-- paper:arxiv-2411-14691 -->
  <!-- /paper:arxiv-2411-14691 -->
- **Vehicle single track modeling using physics guided neural differential equations** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2403.11648) <!-- paper:arxiv-2403-11648 -->
  <!-- /paper:arxiv-2403-11648 -->
<!-- category-physics-informed:end -->


<!-- category-info-world-model:start -->

<a name="category-world-model"></a>

## World Models for Autonomous Driving

Driving-scene prediction and generation in video, occupancy, BEV, 3D/4D geometry and learned latent states.

<!-- category-info-world-model:end -->

<!-- category-world-model:start -->
<!-- year:2026 -->

<a name="world-model-2026"></a>

### 2026

- **ActWorld-JEPA: Action-Conditioned JEPA World Models Meet Latent Planning for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.16579) · [Code](https://github.com/adept-thu/ActWorld-JEPA) · [Project](https://adept-thu.github.io/ActWorld-JEPA/) <!-- paper:arxiv-2611-16579 -->
  <!-- /paper:arxiv-2611-16579 -->
- **Adaptive-WAM: Quality-Guided Early-Exit Planning from Intermediate Video-Diffusion Features** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.06008) <!-- paper:arxiv-2608-06008 -->
  <!-- /paper:arxiv-2608-06008 -->
- **AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.11060) · [Project](https://afforddrive3d.github.io/) <!-- paper:arxiv-2610-11060 -->
  <!-- /paper:arxiv-2610-11060 -->
- **APLaW-V2X: Asynchronous Persistent Latent Worlds for Cooperative Generative Planning** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.35487) <!-- paper:arxiv-2611-35487 -->
  <!-- /paper:arxiv-2611-35487 -->
- **Apollo World: Building Driveable Worlds at Scale** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.36445) <!-- paper:arxiv-2611-36445 -->
  <!-- /paper:arxiv-2611-36445 -->
- **AR-WAM: efficient streaming world-action modeling for autonomous driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.21851) <!-- paper:arxiv-2611-21851 -->
  <!-- /paper:arxiv-2611-21851 -->
- **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.07031) · [Project](https://liujiuming123.github.io/Artemis/) <!-- paper:arxiv-2610-07031 -->
  <!-- /paper:arxiv-2610-07031 -->
- **Auto-JEPA: A Latent World Model of Continuous Intent for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.29031) <!-- paper:arxiv-2607-29031 -->
  <!-- /paper:arxiv-2607-29031 -->
- **BadDreamer: Transferable Backdoor Attacks against Video World Models for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.21172) <!-- paper:arxiv-2606-21172 -->
  <!-- /paper:arxiv-2606-21172 -->
- **Beyond the Camera: A Tri-Modal Driving World Model for Future RGB, Thermal, and LiDAR Forecasting in Adverse Weather** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.22669) <!-- paper:arxiv-2611-22669 -->
  <!-- /paper:arxiv-2611-22669 -->
- **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.36334) <!-- paper:arxiv-2611-36334 -->
  <!-- /paper:arxiv-2611-36334 -->
- **BrainWAM: Action-Space Coordination of Semantic Priors and Predictive Dynamics for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.12854) <!-- paper:arxiv-2608-12854 -->
  <!-- /paper:arxiv-2608-12854 -->
- **Breaking survivorship bias in driving world models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.11516) · [Project](https://zihaosheng.github.io/NWM/) <!-- paper:arxiv-2611-11516 -->
  <!-- /paper:arxiv-2611-11516 -->
- **Bridging Scene Generation and Planning: Driving with World Model via Unifying Vision and Motion Representation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.14948) · [Code](https://github.com/TabGuigui/WorldDrive) <!-- paper:arxiv-2603-14948 -->
  <!-- /paper:arxiv-2603-14948 -->
- **CaFe: Causally Faithful Conditional Traffic Scenario Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.22855) <!-- paper:arxiv-2611-22855 -->
  <!-- /paper:arxiv-2611-22855 -->
- **CascadeOcc: Rethinking 3D Occupancy World Models with Cascaded VQ Representations** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.27644) <!-- paper:arxiv-2606-27644 -->
  <!-- /paper:arxiv-2606-27644 -->
- **CausalDrive: Real-time Causal World Models for Autonomous Driving** · *ECCV, 2026* · [Paper](https://eccv.ecva.net/virtual/2026/poster/3753) <!-- paper:arxiv-2606-15341 -->
  <!-- /paper:arxiv-2606-15341 -->
- **CoDrive: Cross-Vehicle World-Consistent Video Generation with Precise Trajectory Control for Cooperative Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.34749) <!-- paper:arxiv-2609-34749 -->
  <!-- /paper:arxiv-2609-34749 -->
- **CoIRL-AD: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving** · *ICML, 2026* · [Paper](https://proceedings.mlr.press/v306/zheng26z.html) · [Code](https://github.com/SEU-zxj/CoIRL-AD) <!-- paper:arxiv-2510-12560 -->
  <!-- /paper:arxiv-2510-12560 -->
- **CoWorld-VLA: Thinking in a Multi-Expert World Model for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2605.10426) · [Code](https://github.com/AFARI-Research/CoWorld-VLA) <!-- paper:arxiv-2605-10426 -->
  <!-- /paper:arxiv-2605-10426 -->
- **CrashDojo: Accident-Grounded World Models as Closed-Loop Safety Examiners for Autonomous Driving Planners** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.35682) · [Code](https://github.com/HaoyunT/CrashDojo) · [Project](https://crashdojo.github.io/) <!-- paper:arxiv-2611-35682 -->
  <!-- /paper:arxiv-2611-35682 -->
- **CRISP: A Spatiotemporal Camera-Radar Backbone for Driving via Forecasting-Based World-Model Pretraining** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.04541) <!-- paper:arxiv-2607-04541 -->
  <!-- /paper:arxiv-2607-04541 -->
- **DA-WAM: Decision-Aligned Future Latents for Driving World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.19085) <!-- paper:arxiv-2608-19085 -->
  <!-- /paper:arxiv-2608-19085 -->
- **DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving** · *International Conference on Machine Learning, 2026* · [Paper](https://proceedings.mlr.press/v306/zhang26gq.html) <!-- paper:paper-7c5e6131885b -->
  <!-- /paper:paper-7c5e6131885b -->
- **Diffusion Transformer World-Action Model for AV Scene Prediction** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.12987) <!-- paper:arxiv-2606-12987 -->
  <!-- /paper:arxiv-2606-12987 -->
- **Directional Pullback Regularization for Long-Horizon Rollout of Latent World Models in Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.16139) <!-- paper:arxiv-2610-16139 -->
  <!-- /paper:arxiv-2610-16139 -->
- **Discrete-WAM: Unified Discrete Vision-Action Token Editing for World-Policy Learning** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.05645) <!-- paper:arxiv-2606-05645 -->
  <!-- /paper:arxiv-2606-05645 -->
- **Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2605.21139) · [Project](https://wuyang98.github.io/CoPhy/) <!-- paper:arxiv-2605-21139 -->
  <!-- /paper:arxiv-2605-21139 -->
- **Do Occupancy World Models Really Follow Actions?** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.32029) <!-- paper:arxiv-2611-32029 -->
  <!-- /paper:arxiv-2611-32029 -->
- **Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.24840) · [Code](https://github.com/binayksingh/does-action-matter) <!-- paper:arxiv-2611-24840 -->
  <!-- /paper:arxiv-2611-24840 -->
- **Dreamer-SAC: Off-Policy Learning in Latent World Models for Sample-Efficient Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.10386) <!-- paper:arxiv-2608-10386 -->
  <!-- /paper:arxiv-2608-10386 -->
- **DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.24587) <!-- paper:arxiv-2603-24587 -->
  <!-- /paper:arxiv-2603-24587 -->
- **Drive-HWM: Hierarchical World Models for Dynamic-Latent Guided Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.03572) <!-- paper:arxiv-2609-03572 -->
  <!-- /paper:arxiv-2609-03572 -->
- **Drive2Gauss: FeedForward 4D Gaussian Reconstruction from Multimodal Generative Driving Videos** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.26585) · [Project](https://zttt04.github.io/Drive2Gauss_page/) <!-- paper:arxiv-2610-26585 -->
  <!-- /paper:arxiv-2610-26585 -->
- **DriveCache: Action-Aware Caching for Driving World Model Inference** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.16354) <!-- paper:arxiv-2608-16354 -->
  <!-- /paper:arxiv-2608-16354 -->
- **DriveForge: An Open Foundation for Multi-Camera Driving Video Synthesis and Real-Time Simulation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2612.03708) <!-- paper:arxiv-2612-03708 -->
  <!-- /paper:arxiv-2612-03708 -->
- **DriveLaW: Unifying Planning and Video Generation in a Latent Driving World** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_DriveLaW_Unifying_Planning_and_Video_Generation_in_a_Latent_Driving_CVPR_2026_paper.html) <!-- paper:paper-52c10eb0191f -->
  <!-- /paper:paper-52c10eb0191f -->
- **DriveOddsBench: Are Driving Video World Models Aligned with Real-World Odds?** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.29275) · [Code](https://github.com/hhjj233/DriveOddsBench) · [Project](https://hhjj233.github.io/DriveOddsBench-page/) <!-- paper:arxiv-2611-29275 -->
  <!-- /paper:arxiv-2611-29275 -->
- **Driver-WM: A Driver-Centric Traffic-Conditioned Latent World Model for In-Cabin Dynamics Rollout** · *ECCV, 2026* · [Paper](https://eccv.ecva.net/virtual/2026/poster/3775) <!-- paper:arxiv-2605-05092 -->
  <!-- /paper:arxiv-2605-05092 -->
- **DriveReferee: Geometric Safety Verdicts Need Not Be Learned for Driving World-Action Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.22762) <!-- paper:arxiv-2609-22762 -->
  <!-- /paper:arxiv-2609-22762 -->
- **DriveRender: Geometry-Grounded Autoregressive Generative Rendering for Driving Scenes** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.40556) · [Project](https://xujiayi777.github.io/DriveRender/) <!-- paper:arxiv-2611-40556 -->
  <!-- /paper:arxiv-2611-40556 -->
- **DriveUniTok: A Unified Multimodal Tokenizer for Driving World-Action Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.35044) <!-- paper:arxiv-2610-35044 -->
  <!-- /paper:arxiv-2610-35044 -->
- **DriveVLA-W0: World Models Amplify Data Scaling Law in Autonomous Driving** · *ICLR, 2026* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d70423f59c5fdd24f0dd3fa52e34623-Abstract-Conference.html) <!-- paper:arxiv-2510-12796 -->
  <!-- /paper:arxiv-2510-12796 -->
- **DriveWLA: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.17903) <!-- paper:arxiv-2610-17903 -->
  <!-- /paper:arxiv-2610-17903 -->
- **DriveWorld3D Evidence Constrained 3D World Modeling and Generative Simulation for Real-World Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.22450) <!-- paper:arxiv-2610-22450 -->
  <!-- /paper:arxiv-2610-22450 -->
- **Driving World Models Move the Camera, Not the Scene** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.15260) · [Project](https://joefeng0571.github.io/retime-compose/) <!-- paper:arxiv-2611-15260 -->
  <!-- /paper:arxiv-2611-15260 -->
- **Efficient World-Model Planning via Physics-Guided Search Distillation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.24171) <!-- paper:arxiv-2611-24171 -->
  <!-- /paper:arxiv-2611-24171 -->
- **Ego-Dynamics-Augmented World Model for Autonomous Driving with Zero-Shot Cross-Embodiment Adaptation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.13410) <!-- paper:arxiv-2607-13410 -->
  <!-- /paper:arxiv-2607-13410 -->
- **FAR-Drive: Frame-AutoRegressive Video Generation for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.14938) <!-- paper:arxiv-2603-14938 -->
  <!-- /paper:arxiv-2603-14938 -->
- **ForgeDrive: Bidirectional Cross-Conditioning for Unified Visual-Action Generation in Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.31226) <!-- paper:arxiv-2606-31226 -->
  <!-- /paper:arxiv-2606-31226 -->
- **GaussianDWM++: Language-Grounded 3D Gaussian Driving World Model for Unified Scene Understanding, Editing, and Multi-Modal Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.16234) <!-- paper:arxiv-2608-16234 -->
  <!-- /paper:arxiv-2608-16234 -->
- **GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_GaussianDWM_3D_Gaussian_Driving_World_Model_for_Unified_Scene_Understanding_CVPR_2026_paper.html) · [Code](https://github.com/dtc111111/GaussianDWM) <!-- paper:arxiv-2512-23180 -->
  <!-- /paper:arxiv-2512-23180 -->
- **GEM: Generating LiDAR World Model via Deformable Mamba** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_GEM_Generating_LiDAR_World_Model_via_Deformable_Mamba_CVPR_2026_paper.html) · [Code](https://github.com/wuyang98/GEM) <!-- paper:arxiv-2605-07326 -->
  <!-- /paper:arxiv-2605-07326 -->
- **GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html) · [Code](https://github.com/mr-d-self-driving/geniedrive) <!-- paper:genie-drive -->
  <!-- /paper:genie-drive -->
- **GenLPO: Generation-Informed Local Preference Optimization for Driving World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.38965) <!-- paper:arxiv-2611-38965 -->
  <!-- /paper:arxiv-2611-38965 -->
- **GenOne: Generate Once, Render Multiple Views for Multi-Camera Driving Video Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.41524) · [Project](https://lty2226262.github.io/genone/) <!-- paper:arxiv-2611-41524 -->
  <!-- /paper:arxiv-2611-41524 -->
- **Geographic Diversity Beats Data Volume for Cross-Domain Generalization in Zero-Label JEPA Driving World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.04500) <!-- paper:arxiv-2607-04500 -->
  <!-- /paper:arxiv-2607-04500 -->
- **GeoTex: Geometry-as-Texture Encoding and History-Grounded 4D Occupancy Forecasting** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.33693) <!-- paper:arxiv-2611-33693 -->
  <!-- /paper:arxiv-2611-33693 -->
- **GeoWAM: Visual Geometry World Action Models for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.23486) <!-- paper:arxiv-2608-23486 -->
  <!-- /paper:arxiv-2608-23486 -->
- **GeoWM: Efficient Direct World Modeling in Explicit Geometry** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.07381) <!-- paper:arxiv-2610-07381 -->
  <!-- /paper:arxiv-2610-07381 -->
- **GeoWorldAD: Geometry World Action Model for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.17521) <!-- paper:arxiv-2607-17521 -->
  <!-- /paper:arxiv-2607-17521 -->
- **GraphWorld: Long-Horizon Planning with World Models for End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.16274) <!-- paper:arxiv-2606-16274 -->
  <!-- /paper:arxiv-2606-16274 -->
- **GuidedWAM: Training-Free Energy Guidance for World Action Models in Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.07912) <!-- paper:arxiv-2611-07912 -->
  <!-- /paper:arxiv-2611-07912 -->
- **HEAT: Heterogeneous End-to-End Autonomous Driving via Trajectory-Guided World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2605.19631) <!-- paper:arxiv-2605-19631 -->
  <!-- /paper:arxiv-2605-19631 -->
- **HelloWorld: Towards Practical Applications of Generative Driving World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.28931) · [Project](https://helloworld-4d.github.io) <!-- paper:arxiv-2609-28931 -->
  <!-- /paper:arxiv-2609-28931 -->
- **HERMES++: Toward a Unified Driving World Model for 3D Scene Understanding and Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2604.28196) · [Project](https://h-embodvis.github.io/HERMESV2/) <!-- paper:arxiv-2604-28196 -->
  <!-- /paper:arxiv-2604-28196 -->
- **How Can Driving World Models Do Counterfactual Prediction?** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.11601) <!-- paper:arxiv-2608-11601 -->
  <!-- /paper:arxiv-2608-11601 -->
- **HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.20988) <!-- paper:arxiv-2607-20988 -->
  <!-- /paper:arxiv-2607-20988 -->
- **Imagine Smarter, Drive Faster: Efficient World Modeling for Decision-Aware Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.28779) · [Code](https://github.com/MoyangSensei/FastWorld) <!-- paper:arxiv-2611-28779 -->
  <!-- /paper:arxiv-2611-28779 -->
- **InfraWorld: Motion-Aware World Modeling for Roadside 4D Occupancy Forecasting** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.14544) <!-- paper:arxiv-2610-14544 -->
  <!-- /paper:arxiv-2610-14544 -->
- **Interpreting Driving World Models with Spatial Block-Sparse Features** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.41523) <!-- paper:arxiv-2611-41523 -->
  <!-- /paper:arxiv-2611-41523 -->
- **Is Energy Guidance All You Need? Training-Free Norm Injection for Driving World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.10781) <!-- paper:arxiv-2607-10781 -->
  <!-- /paper:arxiv-2607-10781 -->
- **Kinematics-Aware Latent World Models for Data-Efficient Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.07264) <!-- paper:arxiv-2603-07264 -->
  <!-- /paper:arxiv-2603-07264 -->
- **LaGen: Towards Autoregressive LiDAR Scene Generation** · *ECCV, 2026* · [Paper](https://eccv.ecva.net/virtual/2026/poster/4888) · [Code](https://github.com/szzhou88/LaGen) <!-- paper:arxiv-2511-21256 -->
  <!-- /paper:arxiv-2511-21256 -->
- **LandV: Multimodal World Modeling for Autonomous Driving via Modality-Aligned Asymmetric Dual-Stream Architecture** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.38945) <!-- paper:arxiv-2611-38945 -->
  <!-- /paper:arxiv-2611-38945 -->
- **Latent Chain-of-Thought World Modeling for End-to-End Autonomous Driving** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Tan_Latent_Chain-of-Thought_World_Modeling_for_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) <!-- paper:latent-cot-drive -->
  <!-- /paper:latent-cot-drive -->
- **Latent World Models for Automated Driving: A Unified Taxonomy, Evaluation Framework, and Open Challenges** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.09086) <!-- paper:arxiv-2603-09086 -->
  <!-- /paper:arxiv-2603-09086 -->
- **Learning Agent-Centric Vision-Language-Action World Models for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.22880) · [Project](https://agentworld-ad.github.io/) <!-- paper:arxiv-2611-22880 -->
  <!-- /paper:arxiv-2611-22880 -->
- **Learning to Interact in Multi-Agent Self-Play for Controllable Autonomous Driving Scenario Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.24876) <!-- paper:arxiv-2611-24876 -->
  <!-- /paper:arxiv-2611-24876 -->
- **LIDAR-AD: A Decoder-Free Latent-Interaction Dreamer with Action-Residual Chains for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.11964) <!-- paper:arxiv-2607-11964 -->
  <!-- /paper:arxiv-2607-11964 -->
- **LiSTAR: Ray-Centric World Models for 4D LiDAR Sequences in Autonomous Driving** · *ECCV, 2026* · [Paper](https://eccv.ecva.net/virtual/2026/poster/5672) · [Code](https://github.com/ocean-luna/LiSTAR) <!-- paper:arxiv-2511-16049 -->
  <!-- /paper:arxiv-2511-16049 -->
- **Long-Horizon Consistent and Interaction-Aware World Models for Multi-Style End-to-End Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.03225) <!-- paper:arxiv-2609-03225 -->
  <!-- /paper:arxiv-2609-03225 -->
- **Long-term Traffic Simulation via Structured Autoregressive Modeling** · *ECCV, 2026* · [Paper](https://eccv.ecva.net/virtual/2026/poster/5085) <!-- paper:arxiv-2606-31209 -->
  <!-- /paper:arxiv-2606-31209 -->
- **M$^\\text{4}$World: A Multi-view Multimodal Driving World Model for Interactive Object Manipulation and Minute-long Streaming** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.14005) <!-- paper:arxiv-2607-14005 -->
  <!-- /paper:arxiv-2607-14005 -->
- **MAD: Motion Appearance Decoupling for efficient Driving World Models** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Rahimi_MAD_Motion_Appearance_Decoupling_for_efficient_Driving_World_Models_CVPR_2026_paper.html) · [Project](https://vita-epfl.github.io/MAD-World-Model/) <!-- paper:arxiv-2601-09452 -->
  <!-- /paper:arxiv-2601-09452 -->
- **MagicDrive3D: Controllable 3D Generation for Any-View Rendering in Street Scenes** · *WACV, 2026* · [Paper](https://openaccess.thecvf.com/content/WACV2026/html/Gao_MagicDrive3D_Controllable_3D_Generation_for_Any-View_Rendering_in_Street_Scenes_WACV_2026_paper.html) · [Project](https://flymin.github.io/magicdrive3d) <!-- paper:arxiv-2405-14475 -->
  <!-- /paper:arxiv-2405-14475 -->
- **Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.22691) <!-- paper:arxiv-2611-22691 -->
  <!-- /paper:arxiv-2611-22691 -->
- **MemAnchorWorld: A Sparse World Model with Horizon-Conditioned Memory Retrieval for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.32745) · [Project](https://memanchorworld.github.io/) <!-- paper:arxiv-2611-32745 -->
  <!-- /paper:arxiv-2611-32745 -->
- **MM-Future: Multi-Mode Joint World-Action Modeling for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.20377) <!-- paper:arxiv-2609-20377 -->
  <!-- /paper:arxiv-2609-20377 -->
- **Momentum: Persistent Dynamics for Video World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.23423) <!-- paper:arxiv-2610-23423 -->
  <!-- /paper:arxiv-2610-23423 -->
- **MomWorld: Momentum-Aware Latent World Model for Long-Horizon Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.33737) <!-- paper:arxiv-2609-33737 -->
  <!-- /paper:arxiv-2609-33737 -->
- **MORE: Learning Motion-Oriented Registers for Driving World Models and Planning** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.14871) <!-- paper:arxiv-2610-14871 -->
  <!-- /paper:arxiv-2610-14871 -->
- **Multi-Agent Embodied Autonomous Driving (MAEAD): From V2X Information Exchange to Shared World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.13840) · [Code](https://github.com/dl-m9/Multi-Agent-Embodied-Autonomous-Driving) <!-- paper:arxiv-2606-13840 -->
  <!-- /paper:arxiv-2606-13840 -->
- **muSync-GS: Physics-Synchronized Driving Video Synthesis for Weather and Geometric Road Hazards** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.04412) <!-- paper:arxiv-2608-04412 -->
  <!-- /paper:arxiv-2608-04412 -->
- **NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.03159) <!-- paper:arxiv-2606-03159 -->
  <!-- /paper:arxiv-2606-03159 -->
- **OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.17688) <!-- paper:arxiv-2610-17688 -->
  <!-- /paper:arxiv-2610-17688 -->
- **OmniDrive: An LLM-Choreographed Multi-Agent World Model with Unified Latent Co-Compression for Multi-View Driving Video Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.17536) <!-- paper:arxiv-2606-17536 -->
  <!-- /paper:arxiv-2606-17536 -->
- **OmniPersist: Persistent Dynamic World Modeling via Coupled Panoramic Evolution** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.32473) · [Project](https://omnipersist.github.io/) <!-- paper:arxiv-2611-32473 -->
  <!-- /paper:arxiv-2611-32473 -->
- **One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.30007) · [Project](https://minwoo0611.github.io/OneLatentWorld) <!-- paper:arxiv-2611-30007 -->
  <!-- /paper:arxiv-2611-30007 -->
- **Orbis 2: A Hierarchical World Model for Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.15898) · [Project](https://lmb-freiburg.github.io/orbis2.github.io/) <!-- paper:arxiv-2607-15898 -->
  <!-- /paper:arxiv-2607-15898 -->
- **OWMDrive: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.30421) <!-- paper:arxiv-2606-30421 -->
  <!-- /paper:arxiv-2606-30421 -->
- **PanDWM: Panoramic 4D Driving World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.19857) · [Project](https://aigeeksgroup.github.io/PanDWM/) <!-- paper:arxiv-2611-19857 -->
  <!-- /paper:arxiv-2611-19857 -->
- **PhysWAM: Physically Consistent World Action Model for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.37970) <!-- paper:arxiv-2609-37970 -->
  <!-- /paper:arxiv-2609-37970 -->
- **PLAN-S: Bridging Planning with Latent Style Dynamics for Autonomous Driving World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.06014) <!-- paper:arxiv-2606-06014 -->
  <!-- /paper:arxiv-2606-06014 -->
- **RadarGen: Automotive Radar Point Cloud Generation from Cameras** · *ECCV, 2026* · [Paper](https://eccv.ecva.net/virtual/2026/poster/4188) · [Project](https://radargen.github.io/) <!-- paper:arxiv-2512-17897 -->
  <!-- /paper:arxiv-2512-17897 -->
- **RAYNOVA: Scale-Temporal Autoregressive World Modeling in Ray Space** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_RAYNOVA_Scale-Temporal_Autoregressive_World_Modeling_in_Ray_Space_CVPR_2026_paper.html) · [Project](https://raynova-ai.github.io/) <!-- paper:arxiv-2602-20685 -->
  <!-- /paper:arxiv-2602-20685 -->
- **ReactDrive: Self-Reactive Driving World Model** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.27024) · [Project](https://reactdrive.github.io/) <!-- paper:arxiv-2611-27024 -->
  <!-- /paper:arxiv-2611-27024 -->
- **ReDrive: Shaping Representations with World Modeling for End-to-End Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.33854) <!-- paper:arxiv-2609-33854 -->
  <!-- /paper:arxiv-2609-33854 -->
- **Residual-Guided Lightweight Reinforcement Learning for Risk-Aware Trajectory Selection with a Frozen World Model** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.22998) <!-- paper:arxiv-2611-22998 -->
  <!-- /paper:arxiv-2611-22998 -->
- **ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving** · *ICLR, 2026* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0b6df1a973b82b3cf7fadca6c387ae5a-Abstract-Conference.html) · [Code](https://github.com/mengtan00/ResWorld.git) <!-- paper:arxiv-2602-10884 -->
  <!-- /paper:arxiv-2602-10884 -->
- **Rethinking Driving World Model as Synthetic Data Generator for Perception Tasks** · *ICLR, 2026* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/db6caae0f83e45e454e2215f07e7c5af-Abstract-Conference.html) · [Project](https://wm-research.github.io/Dream4Drive/) <!-- paper:arxiv-2510-19195 -->
  <!-- /paper:arxiv-2510-19195 -->
- **ReWAM: Reciprocal World Action Models for Interactive Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.39245) <!-- paper:arxiv-2609-39245 -->
  <!-- /paper:arxiv-2609-39245 -->
- **ReWorld: Representation Learning for World Action Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.27504) <!-- paper:arxiv-2606-27504 -->
  <!-- /paper:arxiv-2606-27504 -->
- **Risk-Aware World Model Predictive Control for Generalizable End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2602.23259) <!-- paper:arxiv-2602-23259 -->
  <!-- /paper:arxiv-2602-23259 -->
- **SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.20609) · [Code](https://github.com/ASGuard-UCI/safedrive-vla) <!-- paper:arxiv-2610-20609 -->
  <!-- /paper:arxiv-2610-20609 -->
- **SAFER: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.20107) · [Project](https://ys-qu.github.io/safer-website/) <!-- paper:arxiv-2611-20107 -->
  <!-- /paper:arxiv-2611-20107 -->
- **Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.04364) <!-- paper:arxiv-2609-04364 -->
  <!-- /paper:arxiv-2609-04364 -->
- **See Tomorrow, Act Today: Foresight-Driven Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2605.07195) <!-- paper:arxiv-2605-07195 -->
  <!-- /paper:arxiv-2605-07195 -->
- **Self-Aware Active Learning Enables Continual Improvement in Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.29772) <!-- paper:arxiv-2608-29772 -->
  <!-- /paper:arxiv-2608-29772 -->
- **ShareVerse: Multi-Agent Consistent Video Generation for Shared World Modeling** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.02697) <!-- paper:arxiv-2603-02697 -->
  <!-- /paper:arxiv-2603-02697 -->
- **ShoWorld: Shape-Faithful Multi-Hypothesis Occupancy World Model** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.24457) <!-- paper:arxiv-2611-24457 -->
  <!-- /paper:arxiv-2611-24457 -->
- **SilentWAM: Planning in the Masked State of a Diffusion World Model** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.29125) <!-- paper:arxiv-2611-29125 -->
  <!-- /paper:arxiv-2611-29125 -->
- **SimVTA: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.13781) · [Project](https://opendrivelab.com/) <!-- paper:arxiv-2610-13781 -->
  <!-- /paper:arxiv-2610-13781 -->
- **SWIFT: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.23813) <!-- paper:arxiv-2611-23813 -->
  <!-- /paper:arxiv-2611-23813 -->
- **Toward Physically Consistent Driving Video World Models under Challenging Trajectories** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.24506) · [Project](https://wm-research.github.io/PhyGenesis/) <!-- paper:arxiv-2603-24506 -->
  <!-- /paper:arxiv-2603-24506 -->
- **Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.05072) <!-- paper:arxiv-2611-05072 -->
  <!-- /paper:arxiv-2611-05072 -->
- **U4D: Uncertainty-Aware 4D World Modeling from LiDAR Sequences** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_U4D_Uncertainty-Aware_4D_World_Modeling_from_LiDAR_Sequences_CVPR_2026_paper.html) · [Code](https://github.com/worldbench/U4D) <!-- paper:arxiv-2512-02982 -->
  <!-- /paper:arxiv-2512-02982 -->
- **UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2612.05416) · [Project](https://metarobo.github.io/UniCORN/) <!-- paper:arxiv-2612-05416 -->
  <!-- /paper:arxiv-2612-05416 -->
- **UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving** · *ECCV, 2026* · [Paper](https://eccv.ecva.net/virtual/2026/poster/4081) · [Project](https://unidrive-wm.github.io/UniDrive-WM/) <!-- paper:unidrive-wm -->
  <!-- /paper:unidrive-wm -->
- **Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.01935) <!-- paper:arxiv-2606-01935 -->
  <!-- /paper:arxiv-2606-01935 -->
- **URL-Sim: Unified and Regulated LiDAR Simulation for High-Fidelity Reconstruction of Dynamic Driving Scenes** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.12932) <!-- paper:arxiv-2611-12932 -->
  <!-- /paper:arxiv-2611-12932 -->
- **Vega: Learning to Drive with Natural Language Instructions** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.25741) · [Code](https://github.com/zuosc19/Vega) <!-- paper:arxiv-2603-25741 -->
  <!-- /paper:arxiv-2603-25741 -->
- **Vehicle Dynamics Embedded World Models for Autonomous Driving** · *IEEE Transactions on Intelligent Transportation Systems, 2026* · [Paper](https://doi.org/10.1109/tits.2025.3629083) <!-- paper:arxiv-2512-02417 -->
  <!-- /paper:arxiv-2512-02417 -->
- **VISA: VLM-Guided Instance Semantic Auditing for 3D Occupancy World Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.13460) <!-- paper:arxiv-2606-13460 -->
  <!-- /paper:arxiv-2606-13460 -->
- **WA-JEPA: Rethinking the Video JEPA Paradigm for World-Action Modeling in Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2608.20974) · [Code](https://github.com/AFARI-Research/WA-JEPA) <!-- paper:arxiv-2608-20974 -->
  <!-- /paper:arxiv-2608-20974 -->
- **WALT: Learning World-Model-Aligned Latent Trajectories for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.30436) <!-- paper:arxiv-2609-30436 -->
  <!-- /paper:arxiv-2609-30436 -->
- **WAM-Sim0.1: World Anchored Memory Meets Online RL for Consistent and Realistic Driving Simulation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.07939) · [Project](https://fudan-generative-vision.github.io/WAM-Sim) <!-- paper:arxiv-2611-07939 -->
  <!-- /paper:arxiv-2611-07939 -->
- **World Action Critic (WAC) Model: Joint Foresight and Criticism for Policy Learning** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.22825) <!-- paper:arxiv-2610-22825 -->
  <!-- /paper:arxiv-2610-22825 -->
- **World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2607.10630) <!-- paper:arxiv-2607-10630 -->
  <!-- /paper:arxiv-2607-10630 -->
- **World4Scorer: Outcome-Grounded World Modeling for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.36438) <!-- paper:arxiv-2609-36438 -->
  <!-- /paper:arxiv-2609-36438 -->
- **WorldLens: Full-Spectrum Evaluations of Driving World Models in Real World** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_WorldLens_Full-Spectrum_Evaluations_of_Driving_World_Models_in_Real_World_CVPR_2026_paper.html) · [Code](https://github.com/worldbench/WorldLens) · [Project](https://worldbench.github.io/worldlens) <!-- paper:arxiv-2512-10958 -->
  <!-- /paper:arxiv-2512-10958 -->
- **WorldSplat: Gaussian-Centric Feed-Forward 4D Scene Generation for Autonomous Driving** · *ICLR, 2026* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6fa4a1def9d60b5bf6078e13c900c45c-Abstract-Conference.html) · [Code](https://github.com/xiaomi-research/worldsplat) <!-- paper:arxiv-2509-23402 -->
  <!-- /paper:arxiv-2509-23402 -->
- **WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.14497) <!-- paper:arxiv-2603-14497 -->
  <!-- /paper:arxiv-2603-14497 -->
- **X-Mind: Efficient Visual Chain-of-Thought via Predictive World Model for End-to-End Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.28758) <!-- paper:arxiv-2606-28758 -->
  <!-- /paper:arxiv-2606-28758 -->
- **X-World: Controllable Ego-Centric Multi-Camera World Models for Scalable End-to-End Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2603.19979) <!-- paper:arxiv-2603-19979 -->
  <!-- /paper:arxiv-2603-19979 -->
- **Xiaomi Auto World Model: A Joint World Model Integrating Reconstruction and Generation for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2605.18137) <!-- paper:arxiv-2605-18137 -->
  <!-- /paper:arxiv-2605-18137 -->

<!-- year:2025 -->

<a name="world-model-2025"></a>

### 2025

- **$I^{2}$-World: Intra-Inter Tokenization for Efficient Dynamic 4D Scene Forecasting** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2507.09144) · [Code](https://github.com/lzzzzzm/II-World) <!-- paper:arxiv-2507-09144 -->
  <!-- /paper:arxiv-2507-09144 -->
- **4D Driving Scene Generation With Stereo Forcing** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2509.20251) · [Project](https://jiangxb98.github.io/PhiGensis/) <!-- paper:arxiv-2509-20251 -->
  <!-- /paper:arxiv-2509-20251 -->
- **AD-R1: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving with Impartial World Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2511.20325) <!-- paper:arxiv-2511-20325 -->
  <!-- /paper:arxiv-2511-20325 -->
- **AdaWM: Adaptive World Model based Planning for Autonomous Driving** · *ICLR, 2025* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d4c745dcbaf8ef0d7e145754e31b1516-Abstract-Conference.html) <!-- paper:arxiv-2501-13072 -->
  <!-- /paper:arxiv-2501-13072 -->
- **Aligned Delta-Triplane Transformers as Occupancy World Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.07338) · [Code](https://github.com/kyoran/ADTT) <!-- paper:arxiv-2503-07338 -->
  <!-- /paper:arxiv-2503-07338 -->
- **AVD2: Accident Video Diffusion for Accident Video Description** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2502.14801) · [Project](https://an-answer-tree.github.io/) <!-- paper:arxiv-2502-14801 -->
  <!-- /paper:arxiv-2502-14801 -->
- **CoGen: 3D Consistent Video Generation via Adaptive Conditioning for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.22231) <!-- paper:arxiv-2503-22231 -->
  <!-- /paper:arxiv-2503-22231 -->
- **Cosmos-Drive-Dreams: Scalable Synthetic Driving Data Generation with World Foundation Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2506.09042) · [Project](https://research.nvidia.com/labs/toronto-ai/cosmos_drive_dreams/) <!-- paper:arxiv-2506-09042 -->
  <!-- /paper:arxiv-2506-09042 -->
- **CVD-STORM: Cross-View Video Diffusion with Spatial-Temporal Reconstruction Model for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.07944) · [Project](https://sensetime-fvg.github.io/CVD-STORM) <!-- paper:arxiv-2510-07944 -->
  <!-- /paper:arxiv-2510-07944 -->
- **DiST-4D: Disentangled Spatiotemporal Diffusion with Metric Depth for 4D Driving Scene Generation** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.15208) · [Project](https://royalmelon0505.github.io/DiST-4D/) <!-- paper:arxiv-2503-15208 -->
  <!-- /paper:arxiv-2503-15208 -->
- **DiVE: Efficient Multi-View Driving Scenes Generation Based on Video Diffusion Transformer** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2504.19614) <!-- paper:arxiv-2504-19614 -->
  <!-- /paper:arxiv-2504-19614 -->
- **Dream to Drive with Predictive Individual World Model** · *IEEE T-IV, 2025* · [Paper](https://arxiv.org/abs/2501.16733) · [Code](https://github.com/gaoyinfeng/PIWM) <!-- paper:arxiv-2501-16733 -->
  <!-- /paper:arxiv-2501-16733 -->
- **DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_DriveDreamer4D_World_Models_Are_Effective_Data_Machines_for_4D_Driving_CVPR_2025_paper.html) · [Code](https://github.com/GigaAI-research/DriveDreamer4D) · [Project](https://drivedreamer4d.github.io/) <!-- paper:drivedreamer4d -->
  <!-- /paper:drivedreamer4d -->
- **DriVerse: Navigation World Model for Driving Simulation via Multimodal Trajectory Prompting and Motion Alignment** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2504.18576) · [Code](https://github.com/shalfun/DriVerse) <!-- paper:arxiv-2504-18576 -->
  <!-- /paper:arxiv-2504-18576 -->
- **Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving** · *AAAI, 2025* · [Paper](https://arxiv.org/abs/2408.14197) · [Project](https://drive-occworld.github.io/) <!-- paper:drive-occworld -->
  <!-- /paper:drive-occworld -->
- **DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_DrivingGPT_Unifying_Driving_World_Modeling_and_Planning_with_Multi-modal_Autoregressive_ICCV_2025_paper.html) · [Project](https://rogerchern.github.io/DrivingGPT/) <!-- paper:arxiv-2412-18607 -->
  <!-- /paper:arxiv-2412-18607 -->
- **DualTopo: Spatio-Temporal Lane Graph Generation with Dual Latent World Models and Parallel Query Supervision** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2507.23325) <!-- paper:arxiv-2507-23325 -->
  <!-- /paper:arxiv-2507-23325 -->
- **DynamicCity: Large-Scale 4D Occupancy Generation from Dynamic Scenes** · *ICLR, 2025* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6506964d22ede4d36adae956e6a9919a-Abstract-Conference.html) · [Code](https://github.com/3DTopia/DynamicCity) · [Project](https://dynamic-city.github.io/) <!-- paper:arxiv-2410-18084 -->
  <!-- /paper:arxiv-2410-18084 -->
- **End-to-End Driving with Online Trajectory Evaluation via BEV World Model** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_End-to-End_Driving_with_Online_Trajectory_Evaluation_via_BEV_World_Model_ICCV_2025_paper.html) · [Code](https://github.com/liyingyanUCAS/WoTE) <!-- paper:arxiv-2504-01941 -->
  <!-- /paper:arxiv-2504-01941 -->
- **Enhancing End-to-End Autonomous Driving with Latent World Model** · *ICLR, 2025* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6aa4967920e495e90aeeaa3acf18d019-Abstract-Conference.html) · [Code](https://github.com/BraveGroup/LAW) <!-- paper:arxiv-2406-08481 -->
  <!-- /paper:arxiv-2406-08481 -->
- **Epona: Autoregressive Diffusion World Model for Autonomous Driving** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Epona_Autoregressive_Diffusion_World_Model_for_Autonomous_Driving_ICCV_2025_paper.html) · [Code](https://github.com/Kevin-thu/Epona) · [Project](https://kevin-thu.github.io/Epona/) <!-- paper:arxiv-2506-24113 -->
  <!-- /paper:arxiv-2506-24113 -->
- **From Forecasting to Planning: Policy World Model for Collaborative State-Action Prediction** · *NeurIPS, 2025* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c3b3c5f9297ad0012cfe7188c34cea0e-Abstract-Conference.html) · [Code](https://github.com/6550Zhao/Policy-World-Model) <!-- paper:arxiv-2510-19654 -->
  <!-- /paper:arxiv-2510-19654 -->
- **FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving** · *NeurIPS, 2025* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61466f2c7a87edfa5898665c70af0e90-Abstract-Conference.html) <!-- paper:arxiv-2505-17685 -->
  <!-- /paper:arxiv-2505-17685 -->
- **GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.20523) · [Project](https://wayve.ai/thinking/gaia-2/) <!-- paper:gaia-2 -->
  <!-- /paper:gaia-2 -->
- **GaussianWorld: Gaussian World Model for Streaming 3D Occupancy Prediction** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zuo_GaussianWorld_Gaussian_World_Model_for_Streaming_3D_Occupancy_Prediction_CVPR_2025_paper.html) · [Code](https://github.com/zuosc19/GaussianWorld) <!-- paper:arxiv-2412-10373 -->
  <!-- /paper:arxiv-2412-10373 -->
- **GEM: A Generalizable Ego-Vision Multimodal World Model for Fine-Grained Ego-Motion, Object Dynamics, and Scene Composition Control** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hassan_GEM_A_Generalizable_Ego-Vision_Multimodal_World_Model_for_Fine-Grained_Ego-Motion_CVPR_2025_paper.html) · [Project](https://vita-epfl.github.io/GEM.github.io/) <!-- paper:arxiv-2412-11198 -->
  <!-- /paper:arxiv-2412-11198 -->
- **Generating Multimodal Driving Scenes via Next-Scene Prediction** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Generating_Multimodal_Driving_Scenes_via_Next-Scene_Prediction_CVPR_2025_paper.html) · [Project](https://yanhaowu.github.io/UMGen/) <!-- paper:arxiv-2503-14945 -->
  <!-- /paper:arxiv-2503-14945 -->
- **GeoDrive: 3D Geometry-Informed Driving World Model with Precise Action Control** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2505.22421) <!-- paper:arxiv-2505-22421 -->
  <!-- /paper:arxiv-2505-22421 -->
- **HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_HERMES_A_Unified_Self-Driving_World_Model_for_Simultaneous_3D_Scene_ICCV_2025_paper.html) · [Code](https://github.com/LMD0311/HERMES) · [Project](https://lmd0311.github.io/HERMES/) <!-- paper:arxiv-2501-14729 -->
  <!-- /paper:arxiv-2501-14729 -->
- **ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2508.11428) <!-- paper:arxiv-2508-11428 -->
  <!-- /paper:arxiv-2508-11428 -->
- **InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2512.18850) <!-- paper:arxiv-2512-18850 -->
  <!-- /paper:arxiv-2512-18850 -->
- **Learning to Generate 4D LiDAR Sequences** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2509.11959) <!-- paper:arxiv-2509-11959 -->
  <!-- /paper:arxiv-2509-11959 -->
- **LiDARCrafter: Dynamic 4D World Modeling from LiDAR Sequences** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2508.03692) · [Project](https://lidarcrafter.github.io/) <!-- paper:arxiv-2508-03692 -->
  <!-- /paper:arxiv-2508-03692 -->
- **LongDWM: Cross-Granularity Distillation for Building a Long-Term Driving World Model** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2506.01546) · [Project](https://Wang-Xiaodong1899.github.io/longdwm/) <!-- paper:arxiv-2506-01546 -->
  <!-- /paper:arxiv-2506-01546 -->
- **LSD-3D: Large-Scale 3D Driving Scene Generation with Geometry Grounding** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2508.19204) · [Project](https://princeton-computational-imaging.github.io/LSD-3D/) <!-- paper:arxiv-2508-19204 -->
  <!-- /paper:arxiv-2508-19204 -->
- **MagicDrive-V2: High-Resolution Long Video Generation for Autonomous Driving with Adaptive Control** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Gao_MagicDrive-V2_High-Resolution_Long_Video_Generation_for_Autonomous_Driving_with_Adaptive_ICCV_2025_paper.html) · [Project](https://gaoruiyuan.com/magicdrive-v2/) <!-- paper:arxiv-2411-13807 -->
  <!-- /paper:arxiv-2411-13807 -->
- **MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_MaskGWM_A_Generalizable_Driving_World_Model_with_Video_Mask_Reconstruction_CVPR_2025_paper.html) · [Code](https://github.com/SenseTime-FVG/OpenDWM) <!-- paper:arxiv-2502-11663 -->
  <!-- /paper:arxiv-2502-11663 -->
- **MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.15875) <!-- paper:arxiv-2503-15875 -->
  <!-- /paper:arxiv-2503-15875 -->
- **MindDrive: An All-in-One Framework Bridging World Models and Vision-Language Model for End-to-End Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2512.04441) <!-- paper:arxiv-2512-04441 -->
  <!-- /paper:arxiv-2512-04441 -->
- **MoVieDrive: Urban Scene Synthesis with Multi-Modal Multi-View Video Diffusion Transformer** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2508.14327) <!-- paper:arxiv-2508-14327 -->
  <!-- /paper:arxiv-2508-14327 -->
- **MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations** · *IEEE IV, 2025* · [Paper](https://arxiv.org/abs/2311.11762) <!-- paper:arxiv-2311-11762 -->
  <!-- /paper:arxiv-2311-11762 -->
- **OccProphet: Pushing Efficiency Frontier of Camera-Only 4D Occupancy Forecasting with Observer-Forecaster-Refiner Framework** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2502.15180) · [Code](https://github.com/JLChen-C/OccProphet) <!-- paper:arxiv-2502-15180 -->
  <!-- /paper:arxiv-2502-15180 -->
- **OmniGen: Unified Multimodal Sensor Generation for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2512.14225) <!-- paper:arxiv-2512-14225 -->
  <!-- /paper:arxiv-2512-14225 -->
- **OmniNWM: Omniscient Driving Navigation World Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.18313) · [Project](https://arlo0o.github.io/OmniNWM/) <!-- paper:arxiv-2510-18313 -->
  <!-- /paper:arxiv-2510-18313 -->
- **OpenTwinMap: An Open-Source Digital Twin Generator for Urban Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2511.21925) <!-- paper:arxiv-2511-21925 -->
  <!-- /paper:arxiv-2511-21925 -->
- **Orbis: Overcoming Challenges of Long-Horizon Prediction in Driving World Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2507.13162) · [Project](https://lmb-freiburg.github.io/orbis.github.io/) <!-- paper:arxiv-2507-13162 -->
  <!-- /paper:arxiv-2507-13162 -->
- **Other Vehicle Trajectories Are Also Needed: A Driving World Model Unifies Ego-Other Vehicle Trajectories in Video Latent Space** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.09215) <!-- paper:arxiv-2503-09215 -->
  <!-- /paper:arxiv-2503-09215 -->
- **ProphetDWM: A Driving World Model for Rolling Out Future Actions and Videos** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2505.18650) <!-- paper:arxiv-2505-18650 -->
  <!-- /paper:arxiv-2505-18650 -->
- **Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)** · *NeurIPS, 2025* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c2915bc5961edb04e209a524ec167522-Abstract-Conference.html) <!-- paper:arxiv-2505-16394 -->
  <!-- /paper:arxiv-2505-16394 -->
- **Realistic and Controllable 3D Gaussian-Guided Object Editing for Driving Video Generation** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2508.20471) <!-- paper:arxiv-2508-20471 -->
  <!-- /paper:arxiv-2508-20471 -->
- **ReconDreamer: Crafting World Models for Driving Scene Reconstruction via Online Restoration** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_ReconDreamer_Crafting_World_Models_for_Driving_Scene_Reconstruction_via_Online_CVPR_2025_paper.html) · [Code](https://github.com/GigaAI-research/ReconDreamer) · [Project](https://recondreamer.github.io) <!-- paper:arxiv-2411-19548 -->
  <!-- /paper:arxiv-2411-19548 -->
- **ReSim: Reliable World Simulation for Autonomous Driving** · *NeurIPS, 2025* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f502981cbe221d857ad409450a7917c3-Abstract-Conference.html) · [Project](https://opendrivelab.com/ReSim) <!-- paper:arxiv-2506-09981 -->
  <!-- /paper:arxiv-2506-09981 -->
- **Seeing Clearly, Forgetting Deeply: Revisiting Fine-Tuned Video Generators for Driving Simulation** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2508.16512) <!-- paper:arxiv-2508-16512 -->
  <!-- /paper:arxiv-2508-16512 -->
- **Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving** · *ICLR, 2025* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9c979c7a7bcc6a791c3b492697f97e1e-Abstract-Conference.html) · [Code](https://github.com/getterupper/PreWorld) <!-- paper:arxiv-2502-07309 -->
  <!-- /paper:arxiv-2502-07309 -->
- **Simulating the Visual World with Artificial Intelligence: A Roadmap** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2511.08585) · [Project](https://world-model-roadmap.github.io/) <!-- paper:arxiv-2511-08585 -->
  <!-- /paper:arxiv-2511-08585 -->
- **SparseWorld-TC: Trajectory-Conditioned Sparse Occupancy World Model** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2511.22039) <!-- paper:arxiv-2511-22039 -->
  <!-- /paper:arxiv-2511-22039 -->
- **SparseWorld: A Flexible, Adaptive, and Efficient 4D Occupancy World Model Powered by Sparse and Dynamic Queries** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.17482) · [Code](https://github.com/MSunDYY/SparseWorld) <!-- paper:arxiv-2510-17482 -->
  <!-- /paper:arxiv-2510-17482 -->
- **STAGE: A Stream-Centric Generative World Model for Long-Horizon Driving-Scene Simulation** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2506.13138) · [Project](https://4dvlab.github.io/STAGE/) <!-- paper:arxiv-2506-13138 -->
  <!-- /paper:arxiv-2506-13138 -->
- **Think Before You Drive: World Model-Inspired Multimodal Grounding for Autonomous Vehicles** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2512.03454) <!-- paper:arxiv-2512-03454 -->
  <!-- /paper:arxiv-2512-03454 -->
- **UniFuture: A 4D Driving World Model for Future Generation and Perception** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.13587) · [Code](https://github.com/dk-liang/UniFuture) · [Project](https://dk-liang.github.io/UniFuture/) <!-- paper:arxiv-2503-13587 -->
  <!-- /paper:arxiv-2503-13587 -->
- **UniMLVG: Unified Framework for Multi-view Long Video Generation with Comprehensive Control Capabilities for Autonomous Driving** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_UniMLVG_Unified_Framework_for_Multi-view_Long_Video_Generation_with_Comprehensive_ICCV_2025_paper.html) · [Code](https://github.com/SenseTime-FVG/OpenDWM) · [Project](https://sensetime-fvg.github.io/UniMLVG/) <!-- paper:arxiv-2412-04842 -->
  <!-- /paper:arxiv-2412-04842 -->
- **UniScene: Unified Occupancy-centric Driving Scene Generation** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_UniScene_Unified_Occupancy-centric_Driving_Scene_Generation_CVPR_2025_paper.html) · [Project](https://arlo0o.github.io/uniscene/) <!-- paper:arxiv-2412-05435 -->
  <!-- /paper:arxiv-2412-05435 -->
- **Unlocking Efficient Vehicle Dynamics Modeling via Analytic World Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2502.10012) <!-- paper:arxiv-2502-10012 -->
  <!-- /paper:arxiv-2502-10012 -->
- **VaViM and VaVAM: Autonomous Driving through Video Generative Modeling** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2502.15672) · [Code](https://github.com/valeoai/VideoActionModel) · [Project](https://valeoai.github.io/vavim-vavam/) <!-- paper:arxiv-2502-15672 -->
  <!-- /paper:arxiv-2502-15672 -->
- **Vision-Centric 4D Occupancy Forecasting and Planning via Implicit Residual World Models** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.16729) <!-- paper:arxiv-2510-16729 -->
  <!-- /paper:arxiv-2510-16729 -->
- **VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2505.16377) <!-- paper:arxiv-2505-16377 -->
  <!-- /paper:arxiv-2505-16377 -->
- **World Model-Based End-to-End Scene Generation for Accident Anticipation in Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2507.12762) <!-- paper:arxiv-2507-12762 -->
  <!-- /paper:arxiv-2507-12762 -->
- **World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_World4Drive_End-to-End_Autonomous_Driving_via_Intention-aware_Physical_Latent_World_Model_ICCV_2025_paper.html) · [Code](https://github.com/ucaszyp/World4Drive) <!-- paper:world4drive -->
  <!-- /paper:world4drive -->
- **WorldRFT: Latent World Model Planning with Reinforcement Fine-Tuning for Autonomous Driving** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2512.19133) <!-- paper:arxiv-2512-19133 -->
  <!-- /paper:arxiv-2512-19133 -->

<!-- year:2024 -->

<a name="world-model-2024"></a>

### 2024

- **ACT-Bench: Towards Action Controllable World Models for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.05337) · [Code](https://github.com/turingmotors/ACT-Bench) · [Project](https://turingmotors.github.io/actbench/) <!-- paper:arxiv-2412-05337 -->
  <!-- /paper:arxiv-2412-05337 -->
- **An Efficient Occupancy World Model via Decoupled Dynamic Flow and Image-assisted Training** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.13772) <!-- paper:arxiv-2412-13772 -->
  <!-- /paper:arxiv-2412-13772 -->
- **BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2407.05679) <!-- paper:arxiv-2407-05679 -->
  <!-- /paper:arxiv-2407-05679 -->
- **CarDreamer: Open-Source Learning Platform for World Model based Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2405.09111) · [Code](https://github.com/ucd-dare/CarDreamer) <!-- paper:arxiv-2405-09111 -->
  <!-- /paper:arxiv-2405-09111 -->
- **CarFormer: Self-Driving with Learned Object-Centric Representations** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/753_ECCV_2024_paper.php) · [Project](https://kuis-ai.github.io/CarFormer/) <!-- paper:arxiv-2407-15843 -->
  <!-- /paper:arxiv-2407-15843 -->
- **Copilot4D: Learning Unsupervised World Models for Autonomous Driving via Discrete Diffusion** · *ICLR, 2024* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/1d41343cf93afd6456db3d1820ce1a58-Abstract-Conference.html) <!-- paper:copilot4d -->
  <!-- /paper:copilot4d -->
- **DINO-Foresight: Looking into the Future with DINO** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.11673) · [Project](https://dino-foresight.github.io/) <!-- paper:arxiv-2412-11673 -->
  <!-- /paper:arxiv-2412-11673 -->
- **Doe-1: Closed-Loop Autonomous Driving with Large World Model** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.09627) · [Code](https://github.com/wzzheng/Doe) <!-- paper:arxiv-2412-09627 -->
  <!-- /paper:arxiv-2412-09627 -->
- **DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2410.10429) · [Project](https://gusongen.github.io/DOME) <!-- paper:arxiv-2410-10429 -->
  <!-- /paper:arxiv-2410-10429 -->
- **DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2403.06845) · [Project](https://drivedreamer2.github.io/) <!-- paper:drivedreamer-2 -->
  <!-- /paper:drivedreamer-2 -->
- **DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6416_ECCV_2024_paper.php) · [Code](https://github.com/JeffWang987/DriveDreamer) · [Project](https://drivedreamer.github.io/) <!-- paper:drivedreamer -->
  <!-- /paper:drivedreamer -->
- **DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Min_DriveWorld_4D_Pre-trained_Scene_Understanding_via_World_Models_for_Autonomous_CVPR_2024_paper.html) <!-- paper:arxiv-2405-04390 -->
  <!-- /paper:arxiv-2405-04390 -->
- **Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) · [Code](https://github.com/BraveGroup/Drive-WM) · [Project](https://drive-wm.github.io/) <!-- paper:drive-wm -->
  <!-- /paper:drive-wm -->
- **DrivingDiffusion: Layout-Guided Multi-View Driving Scenarios Video Generation with Latent Diffusion Model** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10097_ECCV_2024_paper.php) · [Code](https://github.com/shalfun/DrivingDiffusion) <!-- paper:drivingdiffusion -->
  <!-- /paper:drivingdiffusion -->
- **DrivingGaussian: Composite Gaussian Splatting for Surrounding Dynamic Autonomous Driving Scenes** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Zhou_DrivingGaussian_Composite_Gaussian_Splatting_for_Surrounding_Dynamic_Autonomous_Driving_Scenes_CVPR_2024_paper.html) <!-- paper:arxiv-2312-07920 -->
  <!-- /paper:arxiv-2312-07920 -->
- **DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.19505) · [Code](https://github.com/YvanYin/DrivingWorld) <!-- paper:arxiv-2412-19505 -->
  <!-- /paper:arxiv-2412-19505 -->
- **From Imitation to Exploration: End-to-end Autonomous Driving based on World Model** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2410.02253) <!-- paper:arxiv-2410-02253 -->
  <!-- /paper:arxiv-2410-02253 -->
- **GenAD: Generalized Predictive Model for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2403.09630) <!-- paper:arxiv-2403-09630 -->
  <!-- /paper:arxiv-2403-09630 -->
- **Generating Out-Of-Distribution Scenarios Using Language Models** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2411.16554) <!-- paper:arxiv-2411-16554 -->
  <!-- /paper:arxiv-2411-16554 -->
- **HoloDrive: Holistic 2D-3D Multi-Modal Street Scene Generation for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.01407) <!-- paper:arxiv-2412-01407 -->
  <!-- /paper:arxiv-2412-01407 -->
- **Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2411.10171) · [Project](https://anantagrg.github.io/Imagine-2-Drive.github.io/) <!-- paper:arxiv-2411-10171 -->
  <!-- /paper:arxiv-2411-10171 -->
- **InfiniCube: Unbounded and Controllable Dynamic 3D Driving Scene Generation with World-Guided Video Models** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.03934) · [Project](https://research.nvidia.com/labs/toronto-ai/infinicube/) <!-- paper:arxiv-2412-03934 -->
  <!-- /paper:arxiv-2412-03934 -->
- **InfinityDrive: Breaking Time Limits in Driving World Models** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.01522) · [Project](https://metadrivescape.github.io/papers_project/InfinityDrive/page.html) <!-- paper:arxiv-2412-01522 -->
  <!-- /paper:arxiv-2412-01522 -->
- **Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2409.15730) · [Code](https://github.com/Sephirex-X/LatentDriver) <!-- paper:arxiv-2409-15730 -->
  <!-- /paper:arxiv-2409-15730 -->
- **LidarDM: Generative LiDAR Simulation in a Generated World** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2404.02903) · [Code](https://github.com/vzyrianov/lidardm) <!-- paper:arxiv-2404-02903 -->
  <!-- /paper:arxiv-2404-02903 -->
- **MagicDrive: Street View Generation with Diverse 3D Geometry Control** · *ICLR, 2024* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/635351dc3d18116d1a44ca31592e2f9a-Abstract-Conference.html) · [Code](https://github.com/cure-lab/MagicDrive) · [Project](https://gaoruiyuan.com/magicdrive/) <!-- paper:magicdrive -->
  <!-- /paper:magicdrive -->
- **Mitigating Covariate Shift in Imitation Learning for Autonomous Vehicles Using Latent Space Generative World Models** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2409.16663) <!-- paper:arxiv-2409-16663 -->
  <!-- /paper:arxiv-2409-16663 -->
- **NeuRAD: Neural Rendering for Autonomous Driving** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Tonderski_NeuRAD_Neural_Rendering_for_Autonomous_Driving_CVPR_2024_paper.html) · [Code](https://github.com/georghess/neurad-studio) · [Project](https://research.zenseact.com/publications/neurad/) <!-- paper:arxiv-2311-15260 -->
  <!-- /paper:arxiv-2311-15260 -->
- **Neural Rendering based Urban Scene Reconstruction for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2402.06826) <!-- paper:arxiv-2402-06826 -->
  <!-- /paper:arxiv-2402-06826 -->
- **OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2409.03272) <!-- paper:arxiv-2409-03272 -->
  <!-- /paper:arxiv-2409-03272 -->
- **OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2405.20337) · [Code](https://github.com/wzzheng/OccSora) <!-- paper:occsora -->
  <!-- /paper:occsora -->
- **OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) · [Code](https://github.com/wzzheng/OccWorld) <!-- paper:occworld -->
  <!-- /paper:occworld -->
- **Panacea: Panoramic and Controllable Video Generation for Autonomous Driving** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Wen_Panacea_Panoramic_and_Controllable_Video_Generation_for_Autonomous_Driving_CVPR_2024_paper.html) · [Project](https://panacea-ad.github.io/) <!-- paper:arxiv-2311-16813 -->
  <!-- /paper:arxiv-2311-16813 -->
- **Physical Informed Driving World Model** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2412.08410) <!-- paper:arxiv-2412-08410 -->
  <!-- /paper:arxiv-2412-08410 -->
- **Planning with Adaptive World Models for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2406.10714) · [Project](https://arunbalajeev.github.io/world_models_planning/world_model_paper.html) <!-- paper:arxiv-2406-10714 -->
  <!-- /paper:arxiv-2406-10714 -->
- **Probing Multimodal LLMs as World Models for Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2405.05956) · [Code](https://github.com/sreeramsa/DriveSim) <!-- paper:arxiv-2405-05956 -->
  <!-- /paper:arxiv-2405-05956 -->
- **RenderWorld: World Model with Self-Supervised 3D Label** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2409.11356) <!-- paper:arxiv-2409-11356 -->
  <!-- /paper:arxiv-2409-11356 -->
- **SceneDiffuser: Efficient and Controllable Driving Simulation Initialization and Rollout** · *NeurIPS, 2024* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/64ff8d0bf0b0fe2b872a42a0de9668f8-Abstract-Conference.html) <!-- paper:arxiv-2412-12129 -->
  <!-- /paper:arxiv-2412-12129 -->
- **Street Gaussians: Modeling Dynamic Urban Scenes with Gaussian Splatting** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/9243_ECCV_2024_paper.php) · [Code](https://github.com/zju3dv/street_gaussians) · [Project](https://zju3dv.github.io/street_gaussians/) <!-- paper:arxiv-2401-01339 -->
  <!-- /paper:arxiv-2401-01339 -->
- **TCLC-GS: Tightly Coupled LiDAR-Camera Gaussian Splatting for Autonomous Driving** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7983_ECCV_2024_paper.php) <!-- paper:arxiv-2404-02410 -->
  <!-- /paper:arxiv-2404-02410 -->
- **Think2Drive: Efficient Reinforcement Learning by Thinking with Latent World Model for Autonomous Driving (in CARLA-v2)** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6129_ECCV_2024_paper.php) <!-- paper:think2drive -->
  <!-- /paper:think2drive -->
- **UnO: Unsupervised Occupancy Fields for Perception and Forecasting** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2406.08691) <!-- paper:arxiv-2406-08691 -->
  <!-- /paper:arxiv-2406-08691 -->
- **Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability** · *NeurIPS, 2024* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a066fb44f2fe0d36cf740c873b8890-Abstract-Conference.html) · [Code](https://github.com/OpenDriveLab/Vista) <!-- paper:vista -->
  <!-- /paper:vista -->
- **Visual Point Cloud Forecasting enables Scalable Autonomous Driving** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Visual_Point_Cloud_Forecasting_enables_Scalable_Autonomous_Driving_CVPR_2024_paper.html) · [Code](https://github.com/OpenDriveLab/ViDAR) <!-- paper:arxiv-2312-17655 -->
  <!-- /paper:arxiv-2312-17655 -->
- **WoVoGen: World Volume-aware Diffusion for Controllable Multi-camera Driving Scene Generation** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10410_ECCV_2024_paper.php) · [Code](https://github.com/LogosIntelligenceLab/WoVoGen) <!-- paper:wovogen -->
  <!-- /paper:wovogen -->

<!-- year:2023 -->

<a name="world-model-2023"></a>

### 2023

- **ADriver-I: A General World Model for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.13549) <!-- paper:arxiv-2311-13549 -->
  <!-- /paper:arxiv-2311-13549 -->
- **Categorical Traffic Transformer: Interpretable and Diverse Behavior Prediction with Tokenized Latent** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2311.18307) <!-- paper:arxiv-2311-18307 -->
  <!-- /paper:arxiv-2311-18307 -->
- **GAIA-1: A Generative World Model for Autonomous Driving** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.17080) · [Project](https://wayve.ai/thinking/introducing-gaia1/) <!-- paper:gaia-1 -->
  <!-- /paper:gaia-1 -->
- **Language-Guided Traffic Simulation via Scene-Level Diffusion** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2306.06344) <!-- paper:arxiv-2306-06344 -->
  <!-- /paper:arxiv-2306-06344 -->
- **OccNeRF: Advancing 3D Occupancy Prediction in LiDAR-Free Environments** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2312.09243) · [Code](https://github.com/LinShan-Bin/OccNeRF) <!-- paper:arxiv-2312-09243 -->
  <!-- /paper:arxiv-2312-09243 -->
- **TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction** · *ICRA, 2023* · [Paper](https://arxiv.org/abs/2303.04116) · [Code](https://github.com/zhejz/TrafficBots) <!-- paper:trafficbots -->
  <!-- /paper:trafficbots -->
- **UniWorld: Autonomous Driving Pre-training via World Models** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2308.07234) <!-- paper:arxiv-2308-07234 -->
  <!-- /paper:arxiv-2308-07234 -->

<!-- year:2022 -->

<a name="world-model-2022"></a>

### 2022

- **Symphony: Learning Realistic and Diverse Agents for Autonomous Driving Simulation** · *arXiv, 2022* · [Paper](https://arxiv.org/abs/2205.03195) <!-- paper:arxiv-2205-03195 -->
  <!-- /paper:arxiv-2205-03195 -->

<!-- year:2018 -->

<a name="world-model-2018"></a>

### 2018

- **Recurrent World Models Facilitate Policy Evolution** · *NeurIPS, 2018* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) · [Project](https://worldmodels.github.io/) <!-- paper:world-models -->
  <!-- /paper:world-models -->
<!-- category-world-model:end -->


<!-- category-info-planning-control:start -->

<a name="category-planning-control"></a>

## Planning, Decision-Making and Control

Motion planning, decision and control policies, reinforcement learning, MPC and safety-constrained control.

<!-- category-info-planning-control:end -->

<!-- category-planning-control:start -->
<!-- year:2027 -->

<a name="planning-control-2027"></a>

### 2027

- **Integrated safety-critical motion planning and control strategy for emergency lane changes of autonomous vehicles** · *Control Engineering Practice, 2027* · [Paper](https://www.sciencedirect.com/science/article/abs/pii/S0967066126005083) <!-- paper:doi-10-1016-j-conengprac-2026-107265 -->
  <!-- /paper:doi-10-1016-j-conengprac-2026-107265 -->

<!-- year:2026 -->

<a name="planning-control-2026"></a>

### 2026

- **Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving** · *arXiv, 2026* · [Paper](https://doi.org/10.48550/arXiv.2610.18167) <!-- paper:arxiv-2610-18167 -->
  <!-- /paper:arxiv-2610-18167 -->
- **Coordinated Steering and Driving Actuation for Autonomous Vehicle Drifting Using Physics-Guided SCvx NMPC** · *Actuators, 2026* · [Paper](https://doi.org/10.3390/act15090456) <!-- paper:doi-10-3390-act15090456 -->
  <!-- /paper:doi-10-3390-act15090456 -->
- **ForeseeDrive: Future-Token Conditioning for Anticipatory Generative Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.14286) <!-- paper:arxiv-2611-14286 -->
  <!-- /paper:arxiv-2611-14286 -->
- **From Proxy Learning to Driving Decisions: A Transfer-Based Framework for Evaluating Future-Aware Autonomous Driving Planners** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.02688) <!-- paper:arxiv-2609-02688 -->
  <!-- /paper:arxiv-2609-02688 -->
- **MPC-Guided Policy Learning for Real-Time Integrated Longitudinal–Lateral–Vertical Vehicle Motion Control** · *IEEE/ASME Transactions on Mechatronics, 2026* · [Paper](https://doi.org/10.1109/tmech.2026.3735941) <!-- paper:doi-10-1109-tmech-2026-3735941 -->
  <!-- /paper:doi-10-1109-tmech-2026-3735941 -->
- **OSWAM: An Effective World Action Model with One-Step Action Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.35850) <!-- paper:arxiv-2610-35850 -->
  <!-- /paper:arxiv-2610-35850 -->
- **TrajWAM: Trajectory-Conditioned Future Learning for Vision-Language Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.24192) <!-- paper:arxiv-2611-24192 -->
  <!-- /paper:arxiv-2611-24192 -->
- **WAM-Flow: Parallel Coarse-to-Fine Motion Planning via Discrete Flow Matching for Autonomous Driving** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_WAM-Flow_Parallel_Coarse-to-Fine_Motion_Planning_via_Discrete_Flow_Matching_for_CVPR_2026_paper.html) · [Code](https://github.com/fudan-generative-vision/WAM-Flow) <!-- paper:arxiv-2512-06112 -->
  <!-- /paper:arxiv-2512-06112 -->
- **AXE: AlpaSim E2E Closed Loop Challenge Technical Report** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.30511) <!-- paper:arxiv-2611-30511 -->
  <!-- /paper:arxiv-2611-30511 -->

<!-- year:2025 -->

<a name="planning-control-2025"></a>

### 2025

- **Flow Matching-Based Autonomous Driving Planning with Advanced Interactive Behavior Modeling** · *NeurIPS, 2025* · [Paper](https://papers.neurips.cc/paper_files/paper/2025/hash/36d1e8aa9ceec3b781682bf5e63c31bf-Abstract-Conference.html) · [Code](https://github.com/DiffusionAD/Flow-Planner) <!-- paper:arxiv-2510-11083 -->
  <!-- /paper:arxiv-2510-11083 -->
- **Intelligent Vehicle Driving Decisions and Longitudinal–Lateral Trajectory Planning Considering Road Surface State Mutation** · *Actuators, 2025* · [Paper](https://www.mdpi.com/2076-0825/14/9/431) <!-- paper:doi-10-3390-act14090431 -->
  <!-- /paper:doi-10-3390-act14090431 -->
- **Predictive Ecological Cooperative Control of Electric Vehicles Platoon on Hilly Roads** · *Chinese Journal of Mechanical Engineering, 2025* · [Paper](https://doi.org/10.1186/s10033-025-01187-w) <!-- paper:doi-10-1186-s10033-025-01187-w -->
  <!-- /paper:doi-10-1186-s10033-025-01187-w -->
- **考虑胎路附着极限的智能汽车双层路径规划** · *中国公路学报, 2025* · [Paper](https://zgglxb.chd.edu.cn/CN/lexeme/showArticleByLexeme.do?articleID=5206) <!-- paper:doi-10-19721-j-cnki-1001-7372-2025-10-030 -->
  <!-- /paper:doi-10-19721-j-cnki-1001-7372-2025-10-030 -->

<!-- year:2024 -->

<a name="planning-control-2024"></a>

### 2024

- **Adaptive Planning and Control with Time-Varying Tire Models for Autonomous Racing Using Extreme Learning Machine** · *ICRA, 2024* · [Paper](https://doi.org/10.1109/icra57147.2024.10610848) <!-- paper:doi-10-1109-icra57147-2024-10610848 -->
  <!-- /paper:doi-10-1109-icra57147-2024-10610848 -->
- **Friction-adaptive stochastic nonlinear model predictive control for autonomous vehicles** · *Vehicle System Dynamics, 2024* · [Paper](https://doi.org/10.1080/00423114.2023.2219791) <!-- paper:doi-10-1080-00423114-2023-2219791 -->
  <!-- /paper:doi-10-1080-00423114-2023-2219791 -->
- **PlanAgent: A Multi-modal Large Language Agent for Closed-loop Vehicle Motion Planning** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2406.01587) <!-- paper:arxiv-2406-01587 -->
  <!-- /paper:arxiv-2406-01587 -->
- **Safe and Efficient Trajectory Planning Considering Longitudinal and Lateral Coupled Limits** · *IEEE Transactions on Vehicular Technology, 2024* · [Paper](https://doi.org/10.1109/tvt.2024.3367125) <!-- paper:doi-10-1109-tvt-2024-3367125 -->
  <!-- /paper:doi-10-1109-tvt-2024-3367125 -->
- **Safe motion planner for autonomous driving based on LPV MPC and reachability analysis** · *Control Engineering Practice, 2024* · [Paper](https://doi.org/10.1016/j.conengprac.2024.105932) <!-- paper:doi-10-1016-j-conengprac-2024-105932 -->
  <!-- /paper:doi-10-1016-j-conengprac-2024-105932 -->
- **Solving Motion Planning Tasks with a Scalable Generative Model** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2407.02797) · [Code](https://github.com/HorizonRobotics/GUMP) <!-- paper:arxiv-2407-02797 -->
  <!-- /paper:arxiv-2407-02797 -->
- **SubjectDrive: Scaling Generative Data in Autonomous Driving via Subject Control** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2403.19438) · [Project](https://subjectdrive.github.io/) <!-- paper:arxiv-2403-19438 -->
  <!-- /paper:arxiv-2403-19438 -->
- **基于自主漂移的自动驾驶车辆极限工况轨迹规划与控制** · *汽车工程, 2024* · [Paper](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154033079254508380) <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-10-006 -->
  <!-- /paper:doi-10-19562-j-chinasae-qcgc-2024-10-006 -->
- **考虑动态多目标需求的车辆横摆稳定性自适应控制策略** · *汽车工程, 2024* · [Paper](https://castjournals.cast.org.cn/joweb/qcygc/CN/1154021707040936701) <!-- paper:doi-10-19562-j-chinasae-qcgc-2024-12-018 -->
  <!-- /paper:doi-10-19562-j-chinasae-qcgc-2024-12-018 -->

<!-- year:2023 -->

<a name="planning-control-2023"></a>

### 2023

- **BEVGPT: Generative Pre-trained Large Model for Autonomous Driving Prediction, Decision-Making, and Planning** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2310.10357) <!-- paper:arxiv-2310-10357 -->
  <!-- /paper:arxiv-2310-10357 -->
- **Learning Policies for Automated Racing Using Vehicle Model Gradients** · *IEEE Open Journal of Intelligent Transportation Systems, 2023* · [Paper](https://doi.org/10.1109/ojits.2023.3237977) <!-- paper:doi-10-1109-ojits-2023-3237977 -->
  <!-- /paper:doi-10-1109-ojits-2023-3237977 -->
- **Probabilistic Traversability Model for Risk-Aware Motion Planning in Off-Road Environments** · *IROS, 2023* · [Paper](https://doi.org/10.1109/iros55552.2023.10341350) <!-- paper:doi-10-1109-iros55552-2023-10341350 -->
  <!-- /paper:doi-10-1109-iros55552-2023-10341350 -->
- **Real-Time Capable Decision Making for Autonomous Driving Using Reachable Sets** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.12289) <!-- paper:arxiv-2309-12289 -->
  <!-- /paper:arxiv-2309-12289 -->

<!-- year:2022 -->

<a name="planning-control-2022"></a>

### 2022

- **Hierarchical Model-Based Imitation Learning for Planning in Autonomous Driving** · *arXiv, 2022* · [Paper](https://arxiv.org/abs/2210.09539) <!-- paper:arxiv-2210-09539 -->
  <!-- /paper:arxiv-2210-09539 -->
<!-- category-planning-control:end -->


<!-- category-info-adaptation:start -->

<a name="category-adaptation"></a>

## Closed-Loop Learning and Adaptation

Online and continual learning, cross-vehicle generalization, sim-to-real transfer and data-centric improvement.

<!-- category-info-adaptation:end -->

<!-- category-adaptation:start -->
<!-- year:2026 -->

<a name="adaptation-2026"></a>

### 2026

- **DriveCtrl: Conditioned Sim-to-Real Driving Video Generation** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2605.15116) <!-- paper:arxiv-2605-15116 -->
  <!-- /paper:arxiv-2605-15116 -->

<!-- year:2025 -->

<a name="adaptation-2025"></a>

### 2025

- **AnyCar to Anywhere: Learning Universal Dynamics Model for Agile and Adaptive Mobility** · *ICRA, 2025* · [Paper](https://doi.org/10.1109/icra55743.2025.11128396) · [Code](https://github.com/LeCAR-Lab/anycar) · [Project](https://lecar-lab.github.io/anycar/) <!-- paper:arxiv-2409-15783 -->
  <!-- /paper:arxiv-2409-15783 -->
- **Human-Guided Continual Learning for Personalized Decision-Making of Autonomous Driving** · *IEEE Transactions on Intelligent Transportation Systems, 2025* · [Paper](https://doi.org/10.1109/tits.2024.3524609) <!-- paper:doi-10-1109-tits-2024-3524609 -->
  <!-- /paper:doi-10-1109-tits-2024-3524609 -->

<!-- year:2024 -->

<a name="adaptation-2024"></a>

### 2024

- **AgentsCoDriver: Large Language Model Empowered Collaborative Driving with Lifelong Learning** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2404.06345) <!-- paper:arxiv-2404-06345 -->
  <!-- /paper:arxiv-2404-06345 -->
- **AIDE: An Automatic Data Engine for Object Detection in Autonomous Driving** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Liang_AIDE_An_Automatic_Data_Engine_for_Object_Detection_in_Autonomous_CVPR_2024_paper.html) <!-- paper:doi-10-1109-cvpr52733-2024-01392 -->
  <!-- /paper:doi-10-1109-cvpr52733-2024-01392 -->
- **Continuously Learning, Adapting, and Improving: A Dual-Process Approach to Autonomous Driving** · *NeurIPS, 2024* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html) · [Code](https://github.com/PJLab-ADG/LeapAD) · [Project](https://pjlab-adg.github.io/LeapAD/) <!-- paper:leapad -->
  <!-- /paper:leapad -->
<!-- category-adaptation:end -->


<!-- category-info-datasets-simulation:start -->

<a name="category-datasets-simulation"></a>

## Datasets, Simulation and Benchmarks

Datasets, simulators, evaluation protocols and benchmarks for safety, physical consistency and closed-loop driving.

<!-- category-info-datasets-simulation:end -->

<!-- category-datasets-simulation:start -->
<!-- year:2026 -->

<a name="datasets-simulation-2026"></a>

### 2026

- **DrivingGen: A Comprehensive Benchmark for Generative Video World Models in Autonomous Driving** · *ICLR, 2026* · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a940e52cc37f63cd067c52265d1701cd-Abstract-Conference.html) · [Project](https://drivinggen-bench.github.io/) <!-- paper:arxiv-2601-01528 -->
  <!-- /paper:arxiv-2601-01528 -->
- **GWMDriveVLA: A Comprehensive Benchmark for Driving Vision-Language-Action Models** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.40897) <!-- paper:arxiv-2611-40897 -->
  <!-- /paper:arxiv-2611-40897 -->
- **PanoBench: A Panoptic Occupancy Prediction Benchmark for Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2610.23537) · [Code](https://github.com/fengyi233/PanoBench) · [Project](https://mias.group/PanoBench/) <!-- paper:arxiv-2610-23537 -->
  <!-- /paper:arxiv-2610-23537 -->
- **ReactBench-AD: Do Driving VLAs and World-Action Models React to Imminent Hazards in Their Path?** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.20011) <!-- paper:arxiv-2611-20011 -->
  <!-- /paper:arxiv-2611-20011 -->
- **ReactSim-Bench: Benchmarking Reactive Behavior World Model Simulation in Autonomous Driving** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2606.14058) <!-- paper:arxiv-2606-14058 -->
  <!-- /paper:arxiv-2606-14058 -->
- **VehDyn: A Driving World Model Benchmark for Vehicle Dynamics** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2609.33264) <!-- paper:arxiv-2609-33264 -->
  <!-- /paper:arxiv-2609-33264 -->
- **WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2611.36881) <!-- paper:arxiv-2611-36881 -->
  <!-- /paper:arxiv-2611-36881 -->
- **CaRS: A Causal Intervention Segmentation Framework and Benchmark Dataset for Autonomous Driving under Transitional Weather Conditions** · *WACV, 2026* · [Paper](https://openaccess.thecvf.com/content/WACV2026/html/Madhavi_CaRS_A_Causal_Intervention_Segmentation_Framework_and_Benchmark_Dataset_for_WACV_2026_paper.html) <!-- paper:paper-dd07408959ed -->
  <!-- /paper:paper-dd07408959ed -->
- **RAMACoBench: A Real-Time Asynchronous Closed-Loop Benchmark for Autonomous Driving under Realistic Temporal Constraints** · *arXiv, 2026* · [Paper](https://arxiv.org/abs/2612.10347) <!-- paper:arxiv-2612-10347 -->
  <!-- /paper:arxiv-2612-10347 -->
- **V2U4Real: A Real-world Large-scale Dataset for Vehicle-to-UAV Cooperative Perception** · *CVPR, 2026* · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.html) <!-- paper:arxiv-2603-25275 -->
  <!-- /paper:arxiv-2603-25275 -->

<!-- year:2025 -->

<a name="datasets-simulation-2025"></a>

### 2025

- **Advancing Off-Road Autonomous Driving: The Large-Scale ORAD-3D Dataset and Comprehensive Benchmarks** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.16500) · [Code](https://github.com/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD) <!-- paper:arxiv-2510-16500 -->
  <!-- /paper:arxiv-2510-16500 -->
- **Can combined virtual-real testing speed up autonomous vehicle testing? Findings from AEB field experiments** · *Communications in Transportation Research, 2025* · [Paper](https://doi.org/10.1016/j.commtr.2025.100216) <!-- paper:doi-10-1016-j-commtr-2025-100216 -->
  <!-- /paper:doi-10-1016-j-commtr-2025-100216 -->
- **DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_DriveArena_A_Closed-loop_Generative_Simulation_Platform_for_Autonomous_Driving_ICCV_2025_paper.html) <!-- paper:arxiv-2408-00415 -->
  <!-- /paper:arxiv-2408-00415 -->
- **MIPD: A Multi-Sensory Interactive Perception Dataset for Embodied Intelligent Driving** · *IEEE Transactions on Intelligent Transportation Systems, 2025* · [Paper](https://doi.org/10.1109/tits.2025.3593298) · [Data](https://github.com/BUCT-IUSRC/Dataset__MIPD) <!-- paper:doi-10-1109-tits-2025-3593298 -->
  <!-- /paper:doi-10-1109-tits-2025-3593298 -->
- **MUSES: The Multi-sensor Semantic Perception Dataset for Driving Under Uncertainty** · *ECCV, 2025* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7626_ECCV_2024_paper.php) · [Code](https://github.com/timbroed/MUSES) · [Data](https://muses.ethz.ch/) <!-- paper:arxiv-2401-12761 -->
  <!-- /paper:arxiv-2401-12761 -->
- **OmniDrive: A Holistic Vision-Language Dataset for Autonomous Driving with Counterfactual Reasoning** · *CVPR, 2025* · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_OmniDrive_A_Holistic_Vision-Language_Dataset_for_Autonomous_Driving_with_Counterfactual_CVPR_2025_paper.html) · [Code](https://github.com/NVlabs/OmniDrive) <!-- paper:omnidrive -->
  <!-- /paper:omnidrive -->
- **OpenLKA: An Open Dataset of Lane Keeping Assist from Production Vehicles Under Real-World Driving Conditions** · *ITSC, 2025* · [Paper](https://doi.org/10.1109/itsc60802.2025.11423194) · [Code](https://github.com/OpenLKA/OpenLKA) · [Project](https://wangyuhang-cmd.github.io/openlka/) · [Data](https://openlka.github.io/) <!-- paper:doi-10-1109-itsc60802-2025-11423194 -->
  <!-- /paper:doi-10-1109-itsc60802-2025-11423194 -->
- **Promptable Closed-loop Traffic Simulation** · *CoRL, 2025* · [Paper](https://proceedings.mlr.press/v270/tan25a.html) · [Code](https://github.com/Ariostgx/ProSim) · [Project](https://ariostgx.github.io/ProSim/) <!-- paper:arxiv-2409-05863 -->
  <!-- /paper:arxiv-2409-05863 -->
- **Scaling Up Occupancy-centric Driving Scene Generation: Dataset and Method** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2510.22973) <!-- paper:arxiv-2510-22973 -->
  <!-- /paper:arxiv-2510-22973 -->
- **SimWorld: A Unified Benchmark for Simulator-Conditioned Scene Generation via World Model** · *arXiv, 2025* · [Paper](https://arxiv.org/abs/2503.13952) · [Code](https://github.com/Li-Zn-H/SimWorld) <!-- paper:arxiv-2503-13952 -->
  <!-- /paper:arxiv-2503-13952 -->
- **Sto-CAV: A Distributed Simulation Platform for Connected and Automated Vehicles Running With Heterogeneous Technologies and Devices in the Loop** · *IEEE Access, 2025* · [Paper](https://doi.org/10.1109/access.2025.3572358) <!-- paper:doi-10-1109-access-2025-3572358 -->
  <!-- /paper:doi-10-1109-access-2025-3572358 -->
- **UniOcc: A Unified Benchmark for Occupancy Forecasting and Prediction in Autonomous Driving** · *ICCV, 2025* · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_UniOcc_A_Unified_Benchmark_for_Occupancy_Forecasting_and_Prediction_in_ICCV_2025_paper.html) · [Project](https://uniocc.github.io/) <!-- paper:arxiv-2503-24381 -->
  <!-- /paper:arxiv-2503-24381 -->

<!-- year:2024 -->

<a name="datasets-simulation-2024"></a>

### 2024

- **A road surface reconstruction dataset for autonomous driving** · *Scientific Data, 2024* · [Paper](https://www.nature.com/articles/s41597-024-03261-9) · [Code](https://github.com/ztsrxh/RSRD_dev_toolkit) · [Project](https://thu-rsxd.com/rsrd/) · [Data](https://thu-rsxd.com/dxhdiefb/) <!-- paper:doi-10-1038-s41597-024-03261-9 -->
  <!-- /paper:doi-10-1038-s41597-024-03261-9 -->
- **AD-VILS: Implementation and Reliability Validation of Vehicle-in-the-Loop Simulation Platform for Evaluating Autonomous Driving Systems** · *IEEE Access, 2024* · [Paper](https://doi.org/10.1109/access.2024.3492162) <!-- paper:doi-10-1109-access-2024-3492162 -->
  <!-- /paper:doi-10-1109-access-2024-3492162 -->
- **Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving** · *NeurIPS, 2024* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) · [Code](https://github.com/Thinklab-SJTU/Bench2Drive) <!-- paper:arxiv-2406-03877 -->
  <!-- /paper:arxiv-2406-03877 -->
- **Cam4DOcc: Benchmark for Camera-Only 4D Occupancy Forecasting in Autonomous Driving Applications** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_Cam4DOcc_Benchmark_for_Camera-Only_4D_Occupancy_Forecasting_in_Autonomous_Driving_CVPR_2024_paper.html) · [Code](https://github.com/haomo-ai/Cam4DOcc) <!-- paper:arxiv-2311-17663 -->
  <!-- /paper:arxiv-2311-17663 -->
- **Comparison of Waymo rider-only crash data to human benchmarks at 7.1 million miles** · *Traffic Injury Prevention, 2024* · [Paper](https://doi.org/10.1080/15389588.2024.2380786) <!-- paper:arxiv-2312-12675 -->
  <!-- /paper:arxiv-2312-12675 -->
- **DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model** · *NeurIPS, 2024* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/178f4666a84ecdd61e3b85145ed56484-Abstract-Datasets_and_Benchmarks_Track.html) · [Project](https://drivingdojo.github.io/) <!-- paper:arxiv-2410-10738 -->
  <!-- /paper:arxiv-2410-10738 -->
- **Holistic Autonomous Driving Understanding by Bird's-Eye-View Injected Multi-Modal Large Models** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Ding_Holistic_Autonomous_Driving_Understanding_by_Birds-Eye-View_Injected_Multi-Modal_Large_Models_CVPR_2024_paper.html) <!-- paper:arxiv-2401-00988 -->
  <!-- /paper:arxiv-2401-00988 -->
- **Interaction of Autonomous and Manually Controlled Vehicles Multiscenario Vehicle Interaction Dataset** · *IEEE Intelligent Transportation Systems Magazine, 2024* · [Paper](https://research.jku.at/en/publications/interaction-of-autonomous-and-manually-controlled-vehicles-multis/) · [Project](https://www.jku.at/intelligent-transport-systems/forschung/gefoerderte-forschungsprojekte/iamcv/) <!-- paper:doi-10-1109-mits-2024-3378114 -->
  <!-- /paper:doi-10-1109-mits-2024-3378114 -->
- **LaMPilot: An Open Benchmark Dataset for Autonomous Driving with Language Model Programs** · *CVPR, 2024* · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_LaMPilot_An_Open_Benchmark_Dataset_for_Autonomous_Driving_with_Language_CVPR_2024_paper.html) · [Code](https://github.com/PurdueDigitalTwin/LaMPilot) <!-- paper:lampilot -->
  <!-- /paper:lampilot -->
- **LingoQA: Visual Question Answering for Autonomous Driving** · *ECCV, 2024* · [Paper](https://arxiv.org/abs/2312.14115) · [Code](https://github.com/wayveai/LingoQA) <!-- paper:lingoqa -->
  <!-- /paper:lingoqa -->
- **NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking** · *NeurIPS, 2024* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32768f7faf1995026ef9821c696f3404-Abstract-Datasets_and_Benchmarks_Track.html) · [Code](https://github.com/autonomousvision/navsim) <!-- paper:arxiv-2406-15349 -->
  <!-- /paper:arxiv-2406-15349 -->
- **OASim: an Open and Adaptive Simulator based on Neural Rendering for Autonomous Driving** · *arXiv, 2024* · [Paper](https://arxiv.org/abs/2402.03830) · [Code](https://github.com/PJLab-ADG/OASim) · [Project](https://pjlab-adg.github.io/OASim/) <!-- paper:arxiv-2402-03830 -->
  <!-- /paper:arxiv-2402-03830 -->
- **Reason2Drive: Towards Interpretable and Chain-based Reasoning for Autonomous Driving** · *ECCV, 2024* · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3786_ECCV_2024_paper.php) <!-- paper:arxiv-2312-03661 -->
  <!-- /paper:arxiv-2312-03661 -->
- **SimGen: Simulator-conditioned Driving Scene Generation** · *NeurIPS, 2024* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/57c5a7c83b056d74bc97b7db36bd3649-Abstract-Conference.html) <!-- paper:arxiv-2406-09386 -->
  <!-- /paper:arxiv-2406-09386 -->
- **Testing Urban Interaction Scenarios Between Automated Vehicles and Vulnerable Road Users Using a Vehicle-in-The-Loop Test Bench and a Motion Laboratory** · *AVEC, 2024* · [Paper](https://link.springer.com/chapter/10.1007/978-3-031-70392-8_112) <!-- paper:doi-10-1007-978-3-031-70392-8-112 -->
  <!-- /paper:doi-10-1007-978-3-031-70392-8-112 -->
- **Towards learning-based planning: The nuPlan benchmark for real-world autonomous driving** · *ICRA, 2024* · [Paper](https://doi.org/10.1109/icra57147.2024.10610077) · [Code](https://github.com/motional/nuplan-devkit) · [Data](https://www.nuscenes.org/nuplan) <!-- paper:arxiv-2403-04133 -->
  <!-- /paper:arxiv-2403-04133 -->

<!-- year:2023 -->

<a name="datasets-simulation-2023"></a>

### 2023

- **MetaDrive: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning** · *IEEE Transactions on Pattern Analysis and Machine Intelligence, 2023* · [Paper](https://doi.org/10.1109/tpami.2022.3190471) · [Code](https://github.com/metadriverse/metadrive) · [Project](https://metadrive-simulator.readthedocs.io/) <!-- paper:arxiv-2109-12674 -->
  <!-- /paper:arxiv-2109-12674 -->
- **Natural-language-driven Simulation Benchmark and Copilot for Efficient Production of Object Interactions in Virtual Road Scenes** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2312.04008) <!-- paper:arxiv-2312-04008 -->
  <!-- /paper:arxiv-2312-04008 -->
- **NuScenes-MQA: Integrated Evaluation of Captions and QA for Autonomous Driving Datasets using Markup Annotations** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2312.06352) · [Code](https://github.com/turingmotors/NuScenes-MQA) <!-- paper:arxiv-2312-06352 -->
  <!-- /paper:arxiv-2312-06352 -->
- **NuScenes-QA: A Multi-modal Visual Question Answering Benchmark for Autonomous Driving Scenario** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2305.14836) <!-- paper:arxiv-2305-14836 -->
  <!-- /paper:arxiv-2305-14836 -->
- **Rank2Tell: A Multimodal Driving Dataset for Joint Importance Ranking and Reasoning** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2309.06597) · [Project](https://usa.honda-ri.com/rank2tell) <!-- paper:arxiv-2309-06597 -->
  <!-- /paper:arxiv-2309-06597 -->
- **Referring Multi-Object Tracking** · *arXiv, 2023* · [Paper](https://arxiv.org/abs/2303.03366) · [Code](https://github.com/wudongming97/RMOT) <!-- paper:arxiv-2303-03366 -->
  <!-- /paper:arxiv-2303-03366 -->
- **UniSim: A Neural Closed-Loop Sensor Simulator** · *CVPR, 2023* · [Paper](https://openaccess.thecvf.com/content/CVPR2023/html/Yang_UniSim_A_Neural_Closed-Loop_Sensor_Simulator_CVPR_2023_paper.html) · [Project](https://waabi.ai/research/unisim/) <!-- paper:arxiv-2308-01898 -->
  <!-- /paper:arxiv-2308-01898 -->
- **Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research** · *NeurIPS, 2023* · [Paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1838feeb71c4b4ea524d0df2f7074245-Abstract-Datasets_and_Benchmarks.html) · [Code](https://github.com/waymo-research/waymax) <!-- paper:arxiv-2310-08710 -->
  <!-- /paper:arxiv-2310-08710 -->
- **自动驾驶测试公共服务平台建设与思考** · *交通运输工程学报, 2023* · [Paper](https://transport.chd.edu.cn/article/doi/10.19818/j.cnki.1671-1637.2023.06.001) <!-- paper:doi-10-19818-j-cnki-1671-1637-2023-06-001 -->
  <!-- /paper:doi-10-19818-j-cnki-1671-1637-2023-06-001 -->

<!-- year:2021 -->

<a name="datasets-simulation-2021"></a>

### 2021

- **NuPlan: A closed-loop ML-based planning benchmark for autonomous vehicles** · *arXiv, 2021* · [Paper](https://arxiv.org/abs/2106.11810) · [Code](https://github.com/motional/nuplan-devkit) <!-- paper:arxiv-2106-11810 -->
  <!-- /paper:arxiv-2106-11810 -->

<!-- year:2020 -->

<a name="datasets-simulation-2020"></a>

### 2020

- **nuScenes: A Multimodal Dataset for Autonomous Driving** · *CVPR, 2020* · [Paper](https://openaccess.thecvf.com/content_CVPR_2020/html/Caesar_nuScenes_A_Multimodal_Dataset_for_Autonomous_Driving_CVPR_2020_paper.html) · [Code](https://github.com/nutonomy/nuscenes-devkit) · [Data](https://www.nuscenes.org/nuscenes) <!-- paper:arxiv-1903-11027 -->
  <!-- /paper:arxiv-1903-11027 -->

<!-- year:2019 -->

<a name="datasets-simulation-2019"></a>

### 2019

- **DADA-2000: Can Driving Accident be Predicted by Driver Attention? Analyzed by A Benchmark** · *arXiv, 2019* · [Paper](https://arxiv.org/abs/1904.12634) <!-- paper:arxiv-1904-12634 -->
  <!-- /paper:arxiv-1904-12634 -->

<!-- year:2018 -->

<a name="datasets-simulation-2018"></a>

### 2018

- **An Environment for Autonomous Driving Decision-Making** · *HighwayEnv, 2018* · [Paper](https://github.com/Farama-Foundation/HighwayEnv) · [Code](https://github.com/Farama-Foundation/HighwayEnv) · [Project](https://highway-env.farama.org/) <!-- paper:highwayenv -->
  <!-- /paper:highwayenv -->
- **Microscopic Traffic Simulation using SUMO** · *ITSC, 2018* · [Paper](https://doi.org/10.1109/itsc.2018.8569938) · [Code](https://github.com/eclipse-sumo/sumo) · [Project](https://eclipse.dev/sumo/) <!-- paper:doi-10-1109-itsc-2018-8569938 -->
  <!-- /paper:doi-10-1109-itsc-2018-8569938 -->

<!-- year:2017 -->

<a name="datasets-simulation-2017"></a>

### 2017

- **CARLA: An Open Urban Driving Simulator** · *CoRL, 2017* · [Paper](https://proceedings.mlr.press/v78/dosovitskiy17a.html) · [Code](https://github.com/carla-simulator/carla) · [Project](https://carla.org/) <!-- paper:arxiv-1711-03938 -->
  <!-- /paper:arxiv-1711-03938 -->

<!-- year:2012 -->

<a name="datasets-simulation-2012"></a>

### 2012

- **Are we ready for autonomous driving? The KITTI vision benchmark suite** · *CVPR, 2012* · [Paper](https://publikationen.bibliothek.kit.edu/en/1000034452) · [Data](https://www.cvlibs.net/datasets/kitti/) <!-- paper:doi-10-1109-cvpr-2012-6248074 -->
  <!-- /paper:doi-10-1109-cvpr-2012-6248074 -->
<!-- category-datasets-simulation:end -->

<!-- catalog:end -->

## Open-Source Projects and Research Resources

| Resource | Research use |
| --- | --- |
| [CARLA](https://carla.org/) | Urban driving simulation with configurable actors, traffic and sensors. |
| [Eclipse SUMO](https://eclipse.dev/sumo/) | Microscopic traffic simulation and network-level experiments. |
| [HighwayEnv](https://highway-env.farama.org/) | Reinforcement learning benchmarks for tactical driving decisions. |
| [nuPlan devkit](https://github.com/motional/nuplan-devkit) | Data-driven planning benchmarks and closed-loop evaluation. |
| [NAVSIM](https://github.com/autonomousvision/navsim) | Data-driven non-reactive driving simulation and evaluation. |
| [Bench2Drive](https://github.com/Thinklab-SJTU/Bench2Drive) | Scenario-based closed-loop evaluation in CARLA. |

Related collections include [World Model](https://github.com/tsinghua-fib-lab/World-Model), [Awesome World Models](https://github.com/LMD0311/Awesome-World-Model), and [Awesome Knowledge-driven Autonomous Driving](https://github.com/PJLab-ADG/awesome-knowledge-driven-AD).

## Contributing and Updates

See the [contribution guide](CONTRIBUTING.md), [classification guide](docs/paper_collection.md), and [automation guide](docs/automation.md). Candidate metadata that needs review is kept in the [review queue](review/pending.json).

