# Awesome Autonomous Driving Research

面向智能驾驶研究者的开放论文索引。重点收录驾驶世界模型、知识驱动方法及其代表性数据和评测资源。一篇论文只列在一个主方向下，交叉主题用标签标记。

<!-- stats:start -->
**收录 58 篇** · 世界模型 28 篇 · 知识驱动 30 篇 · 最近更新 2026-12-07
<!-- stats:end -->

## Table of Contents

<!-- toc:start -->
- [World Models for Autonomous Driving](#category-world-model)
- [Knowledge-Driven Autonomous Driving](#category-knowledge-driven)
<!-- toc:end -->
- [交叉主题](#交叉主题)
- [贡献与维护](#贡献与维护)
- [参考清单](#参考清单)

<!-- catalog:start -->

<!-- category-info-world-model:start -->

<a name="category-world-model"></a>

## World Models for Autonomous Driving

从生成式视频和 4D 占据预测，到面向闭环仿真、决策和规划的可控驾驶世界模型。

<!-- category-info-world-model:end -->

<!-- category-world-model:start -->
<!-- year:2026 -->

### 2026

<!-- paper:genie-drive -->
- **GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html) · [Code](https://github.com/mr-d-self-driving/geniedrive)  
  Yang, Zhenya · Liu, Zhe · Lu, Yuxiang · Hou, Liping · Miao, Chenxuan · Peng, Siyi · Feng, Bailan · Bai, Xiang · Zhao, Hengshuang  
  先预测动作条件下的 4D 占据，再用它约束多视角驾驶视频生成。论文采用三平面潜表示压缩占据，并评估了预测精度、视频质量和视角一致性。  
  `Occupancy` · `Video Generation` · `Physical AI` · `Scene Generation`
<!-- /paper:genie-drive -->

<!-- paper:latent-cot-drive -->
- **Latent Chain-of-Thought World Modeling for End-to-End Autonomous Driving** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Tan_Latent_Chain-of-Thought_World_Modeling_for_End-to-End_Autonomous_Driving_CVPR_2026_paper.html)  
  Tan, Shuhan · Chitta, Kashyap · Chen, Yuxiao · Tian, Ran · You, Yurong · Wang, Yan · Luo, Wenjie · Cao, Yulong · Krähenbühl, Philipp · Pavone, Marco · Ivanovic, Boris  
  把候选驾驶动作的后果表示为潜空间推理步骤，通过世界模型想象未来并辅助选择动作。作者在端到端驾驶基准上评估了这种面向动作结果的潜空间推理。  
  `Latent Dynamics` · `Predictive World Model` · `Reasoning` · `Planning`
<!-- /paper:latent-cot-drive -->

<!-- paper:unidrive-wm -->
- **UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving** · **ECCV 2026** · [Paper](https://eccv.ecva.net/virtual/2026/poster/4081) · [Project](https://unidrive-wm.github.io/UniDrive-WM/)  
  Xiong, Zhexiao · Ye, Xin · Yaman, Burhan · Cheng, Sheng · Lu, Yiren · Luo, Jingru · Jacobs, Nathan · Ren, Liu  
  在同一视觉语言模型中联合训练场景理解、轨迹规划和轨迹条件的未来图像生成。生成任务为规划提供额外监督，论文在 Bench2Drive 上比较了离散与连续输出表示。  
  `VLM` · `Predictive World Model` · `Planning` · `End-to-End`
<!-- /paper:unidrive-wm -->

<!-- paper:arxiv-2611-36334 -->
- **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.36334)  
  Jiang, Chaokang · Bai, Yucai · Zhou, Peng · Zhang, Frank  
  BoschDreams-7V 将交通状态演化与图像合成分开，先用显式 3D 仿真推进交通并向各相机投影地图与目标框，再由因果扩散 Transformer 合成七路视频。论文评估了长时序的一致性、动作控制与实时渲染能力。  
  `Latent Dynamics` · `Predictive World Model` · `Simulation` · `Diffusion`
<!-- /paper:arxiv-2611-36334 -->

<!-- paper:arxiv-2611-32745 -->
- **MemAnchorWorld: A Sparse World Model with Horizon-Conditioned Memory Retrieval for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.32745) · [Project](https://memanchorworld.github.io/)  
  Jia, Xinyang · Zhang, Yuqi · Wang, Jiakai · Yang, Yahu · Pan, Guandong · Tong, Chao · Liu, Xianglong  
  MemAnchorWorld 针对长时 4D 占据预测中历史线索容易丢失的问题，按预测时刻分层检索查询与点级记忆锚。模型据此校正语义、占据置信度和空间位置，并在 Occ3D-nuScenes 上评估。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2611-32745 -->

<!-- paper:arxiv-2611-27024 -->
- **ReactDrive: Self-Reactive Driving World Model** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.27024) · [Project](https://reactdrive.github.io/)  
  Wang, Yifan · Wang, Xiaoqi · Wu, Cho-Ying · He, Wenbin · You, Chenyu · Ren, Liu  
  ReactDrive 研究驾驶世界模型如何在只给定历史和自车动作时产生其他交通参与者的反应。它用共享智能体状态联合学习交通动态和视频生成，实验评估了交互反应、可控性及生成视频对规划训练的帮助。  
  `Latent Dynamics` · `Predictive World Model` · `Planning`
<!-- /paper:arxiv-2611-27024 -->

<!-- paper:paper-7c5e6131885b -->
- **DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving** · **International Conference on Machine Learning 2026** · [Paper](https://proceedings.mlr.press/v306/zhang26gq.html)  
  Lingjun Zhang · Changjie Wu · Linzhe Shi · Jiangyang Li · Jiaxin Liu · Lei Yang · Hang Zhang · Mu Xu · Hong Wang  
  论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。其主要工作是将道路场景的变化表示为可生成或预测的视频。  
  `Generative World Model` · `Video Generation` · `End-to-End` · `VLM` · `Long Tail`
<!-- /paper:paper-7c5e6131885b -->

<!-- paper:arxiv-2612-03708 -->
- **DriveForge: An Open Foundation for Multi-Camera Driving Video Synthesis and Real-Time Simulation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2612.03708)  
  Chen, Tianle · Tang, Yizao · Wang, Junhao · Xu, Suzhe · Tian, Yiyang · Dai, Qiyu · Chu, Mengyu · Wang, Pengshuai · Chen, Baoquan · Chen, Wenzheng  
  论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。其主要工作是将道路场景的变化表示为可生成或预测的视频。其中，作者通过蒸馏得到可自回归生成的驾驶视频模型。  
  `Generative World Model` · `Video Generation` · `Simulation` · `Multi-View` · `Diffusion`
<!-- /paper:arxiv-2612-03708 -->

<!-- paper:paper-52c10eb0191f -->
- **DriveLaW: Unifying Planning and Video Generation in a Latent Driving World** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_DriveLaW_Unifying_Planning_and_Video_Generation_in_a_Latent_Driving_CVPR_2026_paper.html)  
  Xia, Tianze · Li, Yongkang · Zhou, Lijun · Yao, Jingfeng · Xiong, Kaixin · Sun, Haiyang · Wang, Bing · Ma, Kun · Chen, Guang · Ye, Hangjun · Liu, Wenyu · Wang, Xinggang  
  论文研究驾驶视频生成与场景演化建模，主要方法是面向驾驶视频的生成式模型。其主要工作是将道路场景的变化表示为可生成或预测的视频。  
  `Generative World Model` · `Video Generation` · `Planning` · `Long Tail` · `Diffusion`
<!-- /paper:paper-52c10eb0191f -->

<!-- year:2025 -->

### 2025

<!-- paper:drivedreamer4d -->
- **DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_DriveDreamer4D_World_Models_Are_Effective_Data_Machines_for_4D_Driving_CVPR_2025_paper.html) · [Code](https://github.com/GigaAI-research/DriveDreamer4D) · [Project](https://drivedreamer4d.github.io/)  
  Zhao, Guosheng · Ni, Chaojun · Wang, Xiaofeng · Zhu, Zheng · Zhang, Xueyang · Wang, Yida · Huang, Guan · Chen, Xinze · Wang, Boyuan · Zhang, Youyi · Mei, Wenjun · Wang, Xingang  
  用驾驶世界模型合成新轨迹的视频，将真实与合成数据联合用于 4D 高斯优化。论文在变道等训练分布外视角上评估了重建质量和交通参与者的时空一致性。  
  `4D Reconstruction` · `Video Generation` · `Simulation` · `Scene Generation`
<!-- /paper:drivedreamer4d -->

<!-- paper:drive-occworld -->
- **Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving** · **AAAI 2025** · [Paper](https://arxiv.org/abs/2408.14197) · [Project](https://drive-occworld.github.io/)  
  Yang, Yu · Mei, Jianbiao · Ma, Yukai · Du, Siliang · Chen, Wenqing · Qian, Yijie · Feng, Yuxiang · Liu, Yong  
  用历史 BEV 特征和动作条件预测未来占据及占据流，并通过占据代价为候选轨迹评分。论文在多个驾驶数据集上展示了受控 4D 预测与规划的结合。  
  `Occupancy` · `Predictive World Model` · `BEV` · `Planning`
<!-- /paper:drive-occworld -->

<!-- paper:gaia-2 -->
- **GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.20523) · [Project](https://wayve.ai/thinking/gaia-2/)  
  Russell, Lloyd · Hu, Anthony · Bertoni, Lorenzo · Fedoseev, George · Shotton, Jamie · Arani, Elahe · Corrado, Gianluca  
  以潜空间扩散模型生成跨相机一致的驾驶视频，支持条件化控制自车运动、交通参与者、道路语义和环境因素。作者展示了跨地区场景及稀有事件的生成效果。  
  `Generative World Model` · `Multi-View` · `Diffusion` · `Scene Generation`
<!-- /paper:gaia-2 -->

<!-- paper:driving-world-model-survey -->
- **The Role of World Models in Shaping Autonomous Driving: A Comprehensive Survey** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2502.10498) · [Project](https://github.com/LMD0311/Awesome-World-Model)  
  Tu, Sifan · Zhou, Xin · Liang, Dingkang · Jiang, Xingyu · Zhang, Yumeng · Li, Xiaofan · Bai, Xiang  
  围绕预测输出模态梳理驾驶世界模型，覆盖视频、点云、占据、潜特征和交通地图。论文汇总常用仿真器、数据集与评价指标，并比较代表性方法在生成和驾驶任务上的结果。  
  `Survey` · `Occupancy` · `Video Generation` · `Benchmark`
<!-- /paper:driving-world-model-survey -->

<!-- paper:world4drive -->
- **World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_World4Drive_End-to-End_Autonomous_Driving_via_Intention-aware_Physical_Latent_World_Model_ICCV_2025_paper.html) · [Code](https://github.com/ucaszyp/World4Drive)  
  Zheng, Yupeng · Yang, Pengxuan · Xing, Zebin · Zhang, Qichao · Zheng, Yuhang · Gao, Yinfeng · Li, Pengfei · Zhang, Teng · Xia, Zhongpu · Jia, Peng · Lang, XianPeng · Zhao, Dongbin  
  用视觉基础模型构造含空间与语义信息的潜状态，并根据驾驶意图预测不同候选轨迹对应的未来。作者以自监督对齐真实未来观测，评估了无需手工感知标注的轨迹规划。  
  `Latent Dynamics` · `Physical AI` · `Planning` · `End-to-End`
<!-- /paper:world4drive -->

<!-- year:2024 -->

### 2024

<!-- paper:copilot4d -->
- **Copilot4D: Learning Unsupervised World Models for Autonomous Driving via Discrete Diffusion** · **ICLR 2024** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/1d41343cf93afd6456db3d1820ce1a58-Abstract-Conference.html)  
  Zhang, Lunjun · Xiong, Yuwen · Yang, Ze · Casas, Sergio · Hu, Rui · Urtasun, Raquel  
  先用 VQ-VAE 将复杂传感器观测编码成离散标记，再以离散扩散预测未来点云。论文在多个自动驾驶数据集上评估点云预测的空间误差。  
  `Predictive World Model` · `LiDAR` · `Diffusion` · `Latent Dynamics`
<!-- /paper:copilot4d -->

<!-- paper:drivedreamer-2 -->
- **DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2403.06845) · [Project](https://drivedreamer2.github.io/)  
  Zhao, Guosheng · Wang, Xiaofeng · Zhu, Zheng · Chen, Xinze · Huang, Guan · Bao, Xiaoyi · Wang, Xingang  
  用语言模型把用户描述转换为交通参与者轨迹，结合道路拓扑构造受控的多视角视频。论文验证了生成数据对 3D 检测与跟踪训练的补充作用。  
  `LLM` · `Generative World Model` · `Video Generation` · `Multi-View`
<!-- /paper:drivedreamer-2 -->

<!-- paper:drivedreamer -->
- **DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6416_ECCV_2024_paper.php) · [Code](https://github.com/JeffWang987/DriveDreamer) · [Project](https://drivedreamer.github.io/)  
  Xiaofeng Wang\* · Zheng Zhu · Guan Huang · Chen Xinze · Jiagang Zhu · Jiwen Lu ;  
  从真实驾驶场景训练扩散世界模型，先学习结构化交通约束，再学习未来场景演化。在 nuScenes 上演示了受条件控制的视频生成及驾驶策略生成。  
  `Generative World Model` · `Diffusion` · `Video Generation` · `Scene Generation`
<!-- /paper:drivedreamer -->

<!-- paper:drive-wm -->
- **Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) · [Code](https://github.com/BraveGroup/Drive-WM) · [Project](https://drive-wm.github.io/)  
  Wang, Yuqi · He, Jiawei · Fan, Lue · Li, Hongxin · Chen, Yuntao · Zhang, Zhaoxiang  
  用联合时空建模生成可控的多视角驾驶视频。给定不同候选动作，模型预测多个未来，并用图像奖励评价规划轨迹。  
  `Predictive World Model` · `Multi-View` · `Video Generation` · `Planning`
<!-- /paper:drive-wm -->

<!-- paper:drivingdiffusion -->
- **DrivingDiffusion: Layout-Guided Multi-View Driving Scenarios Video Generation with Latent Diffusion Model** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10097_ECCV_2024_paper.php) · [Code](https://github.com/shalfun/DrivingDiffusion)  
  Li Xiaofan\* · Zhang Yifu\* · Ye Xiaoqing\* ;  
  根据 3D 布局合成多相机驾驶视频，通过多阶段生成和相邻视角信息交换保持时空一致。局部提示和时间滑窗分别用于改善目标质量和延长输出序列。  
  `Video Generation` · `Multi-View` · `Diffusion` · `Scene Generation`
<!-- /paper:drivingdiffusion -->

<!-- paper:magicdrive -->
- **MagicDrive: Street View Generation with Diverse 3D Geometry Control** · **ICLR 2024** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/635351dc3d18116d1a44ca31592e2f9a-Abstract-Conference.html) · [Code](https://github.com/cure-lab/MagicDrive) · [Project](https://gaoruiyuan.com/magicdrive/)  
  Gao, Ruiyuan · Chen, Kai · Xie, Enze · Hong, Lanqing · Li, Zhenguo · Yeung, Dit-Yan · Xu, Qiang  
  融合相机位姿、道路地图、3D 框与文本来控制街景合成，并用跨视角注意力保持多相机输出一致。论文评估了合成数据对 BEV 分割和 3D 检测的作用。  
  `Scene Generation` · `Multi-View` · `Video Generation` · `Diffusion`
<!-- /paper:magicdrive -->

<!-- paper:occsora -->
- **OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2405.20337) · [Code](https://github.com/wzzheng/OccSora)  
  Wang, Lening · Zheng, Wenzhao · Ren, Yilong · Jiang, Han · Cui, Zhiyong · Yu, Haiyang · Lu, Jiwen  
  对动态 3D 占据序列进行时空标记化，再用轨迹条件的扩散 Transformer 生成 4D 占据。实验在 nuScenes 的 Occ3D 标注上评估长序列的布局与时序一致性。  
  `Occupancy` · `Diffusion` · `Simulation` · `Generative World Model`
<!-- /paper:occsora -->

<!-- paper:occworld -->
- **OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) · [Code](https://github.com/wzzheng/OccWorld)  
  Wenzhao Zheng · Weiliang Chen · Yuanhui Huang · Borui Zhang · Yueqi Duan · Jiwen Lu\* ;  
  将 3D 占据编码为离散场景标记，利用时空生成 Transformer 联合预测未来占据和自车轨迹。作者在 nuScenes 上评估了场景演化预测和规划效果。  
  `Occupancy` · `Predictive World Model` · `Planning` · `Latent Dynamics`
<!-- /paper:occworld -->

<!-- paper:think2drive -->
- **Think2Drive: Efficient Reinforcement Learning by Thinking with Latent World Model for Autonomous Driving (in CARLA-v2)** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6129_ECCV_2024_paper.php)  
  Qifeng Li\* · Xiaosong Jia · Shaobo Wang · Junchi Yan ;  
  在 CARLA 中用潜空间世界模型作为神经模拟器，通过基于模型的强化学习训练规划器。论文另提供按驾驶情形组织的测试集和综合考虑路线完成、违规及场景密度的指标。  
  `Latent Dynamics` · `Planning` · `Reinforcement Learning` · `Simulation`
<!-- /paper:think2drive -->

<!-- paper:vista -->
- **Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability** · **NeurIPS 2024** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a066fb44f2fe0d36cf740c873b8890-Abstract-Conference.html) · [Code](https://github.com/OpenDriveLab/Vista)  
  Gao, Shenyuan · Yang, Jiazhi · Chen, Li · Chitta, Kashyap · Qiu, Yihang · Geiger, Andreas · Zhang, Jun · Li, Hongyang  
  利用历史潜特征保持较长预测的一致性，并用指令、轨迹或速度条件生成可控驾驶视频。论文还探索了无需真值动作的候选动作评价。  
  `Generative World Model` · `Video Generation` · `Planning` · `Simulation`
<!-- /paper:vista -->

<!-- paper:wovogen -->
- **WoVoGen: World Volume-aware Diffusion for Controllable Multi-camera Driving Scene Generation** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10410_ECCV_2024_paper.php) · [Code](https://github.com/LogosIntelligenceLab/WoVoGen)  
  Jiachen Lu · Ze Huang · Zeyu Yang · Zhang Jiahui · Li Zhang\* ;  
  先根据自车控制序列预测随时间演化的世界体积，再据此生成相互一致的多相机视频。显式体积表示也为驾驶场景编辑提供了控制接口。  
  `Video Generation` · `Occupancy` · `Multi-View` · `Diffusion`
<!-- /paper:wovogen -->

<!-- year:2023 -->

### 2023

<!-- paper:gaia-1 -->
- **GAIA-1: A Generative World Model for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2309.17080) · [Project](https://wayve.ai/thinking/introducing-gaia1/)  
  Hu, Anthony · Russell, Lloyd · Yeo, Hudson · Murez, Zak · Fedoseev, George · Kendall, Alex · Shotton, Jamie · Corrado, Gianluca  
  把视频、文本与驾驶动作编码为离散标记，以预测下一标记的方式学习道路场景动态。生成过程可由自车动作和场景描述控制，用于探索候选驾驶情形。  
  `Generative World Model` · `Video Generation` · `Simulation`
<!-- /paper:gaia-1 -->

<!-- paper:trafficbots -->
- **TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction** · **ICRA 2023** · [Paper](https://arxiv.org/abs/2303.04116) · [Code](https://github.com/zhejz/TrafficBots)  
  Zhang, Zhejun · Liniger, Alexander · Dai, Dengxin · Yu, Fisher · Van Gool, Luc  
  把数据驱动交通仿真写成多智能体世界模型，以导航目标和潜在驾驶风格控制交通参与者。共享的向量化上下文支持密集场景中的交互仿真和运动预测。  
  `Multi-Agent` · `Simulation` · `Predictive World Model` · `Latent Dynamics`
<!-- /paper:trafficbots -->

<!-- year:2018 -->

### 2018

<!-- paper:world-models -->
- **Recurrent World Models Facilitate Policy Evolution** · **NeurIPS 2018** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) · [Project](https://worldmodels.github.io/)  
  David Ha · Jürgen Schmidhuber  
  用生成模型学习强化学习环境的压缩时空表示，并用表示训练小型控制策略。实验展示了在模型生成的环境中训练策略并迁回原环境的可行性。  
  `Foundations` · `Latent Dynamics` · `Reinforcement Learning`
<!-- /paper:world-models -->

<!-- category-world-model:end -->


<!-- category-info-knowledge-driven:start -->

<a name="category-knowledge-driven"></a>

## Knowledge-Driven Autonomous Driving

关注显式知识、语言与视觉语言模型如何参与场景理解、推理、驾驶决策和规划。

<!-- category-info-knowledge-driven:end -->

<!-- category-knowledge-driven:start -->
<!-- year:2026 -->

### 2026

<!-- paper:knowval -->
- **KnowVal: A Knowledge-Augmented and Value-Guided Autonomous Driving System** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_KnowVal_A_Knowledge-Augmented_and_Value-Guided_Autonomous_Driving_System_CVPR_2026_paper.html)  
  Xia, Zhongyu · Chen, Wenhao · Wang, Yongtao · Yang, Ming-Hsuan  
  把交通法规、防御性驾驶原则和伦理规范组织进知识图谱，按当前驾驶场景检索相关知识。基于人类偏好训练的价值模型进一步评价候选轨迹。  
  `Knowledge Graph` · `Traffic Rules` · `VLM` · `Planning`
<!-- /paper:knowval -->

<!-- paper:opendrivevla -->
- **OpenDriveVLA: Towards End-to-end Autonomous Driving with Large Vision Language Action Model** · **AAAI 2026** · [Paper](https://arxiv.org/abs/2503.23463) · [Code](https://github.com/DriveVLA/OpenDriveVLA) · [Project](https://drivevla.github.io/)  
  Zhou, Xingcheng · Han, Xuyuan · Yang, Feng · Ma, Yunpu · Tresp, Volker · Knoll, Alois  
  将 2D 与 3D 实例表示、自车状态和语言指令对齐，建模交通参与者、场景与自车的空间交互。论文在 nuScenes 上评估了开放环轨迹规划和驾驶问答。  
  `VLA` · `Visual Grounding` · `Reasoning` · `Planning`
<!-- /paper:opendrivevla -->

<!-- paper:spatial-rag-driving -->
- **Spatial Retrieval Augmented Autonomous Driving** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Jia_Spatial_Retrieval_Augmented_Autonomous_Driving_CVPR_2026_paper.html) · [Code](https://github.com/SpatialRetrievalAD/End2End-Planning)  
  Jia, Xiaosong · Zhang, Chenhe · Jiang, Yule · Wong, Songbur · Zhang, Zhiyuan · Chen, Chen · Zhang, Shaofeng · Zhou, Xuanhe · Yang, Xue · Yan, Junchi · Jiang, Yu-Gang  
  用可检索的历史空间信息补充当前感知范围之外或受遮挡的道路区域。论文建立覆盖检测、建图、占据、规划及生成式世界建模的多任务基线。  
  `Knowledge Representation` · `Planning` · `Occupancy` · `Benchmark`
<!-- /paper:spatial-rag-driving -->

<!-- paper:paper-3571116a062c -->
- **AutoMoT: A Unified Vision-Language-Action Model with Asynchronous Mixture -of-Transformers for End-to-End Autonomous Driving** · **ICML 2026** · [Paper](https://proceedings.mlr.press/v306/huang26cb.html) · [Code](https://github.com/OscarHuangWind/AutoMoT)  
  Wenhui Huang · Songyan Zhang · Qihang Huang · Zhidong Wang · Zhiqi Mao · Collister Chua · Zhan Chen · Long Chen · Chen Lv  
  AutoMoT 用逐层共享注意力的混合 Transformer 统一驾驶推理与动作生成，允许各任务按不同频率异步执行。论文另评估了基于扩散微调的动作细化模块，并分析了预训练视觉语言模型在驾驶中的微调需求。  
  `Reasoning` · `Scene Understanding` · `End-to-End` · `VLA` · `VLM` · `Diffusion`
<!-- /paper:paper-3571116a062c -->

<!-- paper:arxiv-2512-10719 -->
- **SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_SpaceDrive_Infusing_Spatial_Awareness_into_VLM-based_Autonomous_Driving_CVPR_2026_paper.html) · [Code](https://github.com/zhenghao2519/SpaceDrive)  
  Li, Peizheng · Zhang, Zhenghao · Holtz, David · Yu, Hang · Yang, Yutong · Lai, Yuzhi · Song, Rui · Geiger, Andreas · Zell, Andreas  
  SpaceDrive 用统一的位置编码表示多视角深度、自车历史状态和指令中的三维坐标，使视觉语言模型能联合处理空间与语义信息，并直接回归轨迹坐标。论文在 nuScenes 和 Bench2Drive 上评估规划表现。  
  `Reasoning` · `Scene Understanding` · `End-to-End` · `Planning` · `VLM` · `Multi-View`
<!-- /paper:arxiv-2512-10719 -->

<!-- paper:arxiv-2612-05416 -->
- **UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2612.05416) · [Project](https://metarobo.github.io/UniCORN/)  
  Yang, Yuxiang · Zhong, Jiaru · Xu, Huaiyuan · Chen, Junliang · Wang, Yi · Chau, Lap-Pui  
  UniCORN 将时序几何表示与文本语义对齐到同一潜空间，让一个视觉语言模型同时完成 4D 占据预测和场景推理。论文还构建了 DriveReason-4D，评估模型能否从历史多视角观测推断未来场景演化。  
  `Reasoning` · `Scene Understanding` · `VLM` · `Multi-View` · `Benchmark`
<!-- /paper:arxiv-2612-05416 -->

<!-- paper:arxiv-2511-13881 -->
- **VLMs Guided Interpretable Decision Making in Autonomous Driving** · **WACV 2026** · [Paper](https://openaccess.thecvf.com/content/WACV2026/html/Hu_VLMs_Guided_Interpretable_Decision_Making_in_Autonomous_Driving_WACV_2026_paper.html)  
  Hu, Xin · Jing, Taotao · Tian, Renran · Ding, Zhengming  
  论文先评估视觉语言模型直接作驾驶决策的可靠性，再用模型生成结构化场景描述来增强视觉输入。多模态架构融合两类信息输出决策和解释，并用视觉语言模型对预测作事后校正。  
  `Reasoning` · `Scene Understanding` · `Decision Making` · `VLM`
<!-- /paper:arxiv-2511-13881 -->

<!-- paper:arxiv-2603-25740 -->
- **Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Drive_My_Way_Preference_Alignment_of_Vision-Language-Action_Model_for_Personalized_CVPR_2026_paper.html)  
  Wang, Zehao · Jiang, Huaide · Dong, Shuaiwu · Wang, Yuping · Qiu, Hang · Li, Jiachen  
  论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。其主要工作是在驾驶任务中联合处理多模态信息与动作输出。  
  `VLA` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2603-25740 -->

<!-- paper:arxiv-2611-40897 -->
- **GWMDriveVLA: A Comprehensive Benchmark for Driving Vision-Language-Action Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.40897)  
  Fu, Pinhan · Guo, Xianda · Zhou, Qian · Luo, Ruijie · Liang, Jian · Peng, Yanlun · Ye, Mang  
  论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。其主要工作是在驾驶任务中联合处理多模态信息与动作输出。  
  `VLA` · `Planning` · `VLM` · `Benchmark`
<!-- /paper:arxiv-2611-40897 -->

<!-- paper:arxiv-2612-02720 -->
- **Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2612.02720)  
  Ganai, Milan · Barkley, Brett · Luo, Katie · Anguelov, Dragomir · Tan, Mingxing · Nikdel, Payam · Burns, Kaylee  
  论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。其主要工作是在驾驶任务中联合处理多模态信息与动作输出。其中，作者利用训练阶段的特权信息进行自蒸馏。  
  `VLA` · `Planning` · `VLM`
<!-- /paper:arxiv-2612-02720 -->

<!-- paper:arxiv-2612-01806 -->
- **Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2612.01806)  
  Hu, Haibo · Huang, Lianming · Li, Qiao · Xue, Chun Jason  
  论文研究驾驶场景理解如何转化为规划或控制，主要方法是通过视觉语言动作模型连接观测与驾驶动作。其主要工作是在驾驶任务中联合处理多模态信息与动作输出。其中，作者用投机解码加速候选轨迹生成。  
  `VLA` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2612-01806 -->

<!-- paper:arxiv-2602-20794 -->
- **VGGDrive: Empowering Vision-Language Models with Cross-View Geometric Grounding for Autonomous Driving** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_VGGDrive_Empowering_Vision-Language_Models_with_Cross-View_Geometric_Grounding_for_Autonomous_CVPR_2026_paper.html)  
  Wang, Jie · Li, Guang · Huang, Zhijian · Dang, Chenxu · Ye, Hangjun · Han, Yahong · Chen, Long  
  论文研究驾驶场景理解与决策中的语义推理，主要方法是用语言或视觉语言模型处理驾驶相关信息。其主要工作是把语言理解或推理能力引入驾驶任务。  
  `Reasoning` · `Scene Understanding` · `Planning` · `VLM`
<!-- /paper:arxiv-2602-20794 -->

<!-- year:2025 -->

### 2025

<!-- paper:alpamayo-r1 -->
- **Alpamayo-R1: Bridging Reasoning and Action Prediction for Generalizable Autonomous Driving in the Long Tail** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2511.00088) · [Code](https://github.com/NVlabs/alpamayo) · [Project](https://www.nvidia.com/en-us/solutions/autonomous-vehicles/alpamayo/llm-info/)  
  NVIDIA · : · Wang, Yan · Luo, Wenjie · Bai, Junjie · Cao, Yulong · Che, Tong · Chen, Ke · Chen, Yuxiao · Diamond, Jenna · Ding, Yifan · Ding, Wenhao · Feng, Liang · Heinrich, Greg · Huang, Jack · Karkus, Peter · Li, Boyi · Li, Pinyi · Lin, Tsung-Yi · Liu, Dongran · Liu, Ming-Yu · Liu, Langechuan · Liu, Zhijian · Lu, Jason · Mao, Yunxiang · Molchanov, Pavlo · Pavao, Lindsey · Peng, Zhenghao · Ranzinger, Mike · Schmerling, Ed · Shen, Shida · Shi, Yunfei · Tariq, Sarah · Tian, Ran · Wekel, Tilman · Weng, Xinshuo · Xiao, Tianjun · Yang, Eric · Yang, Xiaodong · You, Yurong · Zeng, Xiaohui · Zhang, Wenyuan · Ivanovic, Boris · Pavone, Marco  
  把与驾驶行为对齐的因果推理链纳入视觉语言动作模型，用扩散解码器产生轨迹。论文利用强化学习改善推理与动作的一致性，并用长尾场景评估规划表现。  
  `VLA` · `Reasoning` · `Long Tail` · `Planning`
<!-- /paper:alpamayo-r1 -->

<!-- paper:drivevlm -->
- **DriveVLM: The Convergence of Autonomous Driving and Large Vision-Language Models** · **CoRL 2025** · [Paper](https://proceedings.mlr.press/v270/tian25c.html) · [Project](https://tsinghua-mars-lab.github.io/DriveVLM/)  
  Tian, Xiaoyu · Gu, Junru · Li, Bailin · Liu, Yicheng · Wang, Yang · Zhao, Zhiyong · Zhan, Kun · Jia, Peng · Lang, Xianpeng · Zhao, Hang  
  将视觉语言推理拆成场景描述、分析和分层规划，以处理复杂城市交通情形。DriveVLM-Dual 把这种推理与传统驾驶栈结合，并在数据集与实车上评估。  
  `VLM` · `Planning` · `Scene Understanding` · `Long Tail`
<!-- /paper:drivevlm -->

<!-- paper:omnidrive-r1 -->
- **OmniDrive-R1: Reinforcement-driven Interleaved Multi-modal Chain-of-Thought for Trustworthy Vision-Language Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.14044)  
  Zhang, Zhenguo · Zheng, Haohan · Wang, Yishen · Xu, Le · Deng, Tianchen · Chen, Xuefeng · Chen, Qu · Zhang, Bo · Huang, Wuxiong  
  将视觉定位与文字推理交织，模型可在推理过程中放大关键区域来减少对象幻觉。作者用基于跨模态一致性的奖励训练，并在 DriveLMM-o1 上评估推理与答复。  
  `VLM` · `Visual Grounding` · `Reasoning` · `Reinforcement Learning`
<!-- /paper:omnidrive-r1 -->

<!-- paper:omnidrive -->
- **OmniDrive: A Holistic Vision-Language Dataset for Autonomous Driving with Counterfactual Reasoning** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_OmniDrive_A_Holistic_Vision-Language_Dataset_for_Autonomous_Driving_with_Counterfactual_CVPR_2025_paper.html) · [Code](https://github.com/NVlabs/OmniDrive)  
  Wang, Shihao · Yu, Zhiding · Jiang, Xiaohui · Lan, Shiyi · Shi, Min · Chang, Nadine · Kautz, Jan · Li, Ying · Alvarez, Jose M.  
  为 3D 驾驶任务构建带反事实推理的视觉语言数据集，将感知、空间定位、场景推理与规划放进同一评估框架。作者配套训练和评估了驾驶智能体基线。  
  `VLM` · `Counterfactuals` · `Dataset` · `Planning`
<!-- /paper:omnidrive -->

<!-- paper:paper-fe5b1820ca14 -->
- **ReAL-AD: Towards Human-Like Reasoning in End-to-End Autonomous Driving** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_ReAL-AD_Towards_Human-Like_Reasoning_in_End-to-End_Autonomous_Driving_ICCV_2025_paper.html)  
  Lu, Yuhang · Tu, Jiadong · Ma, Yuexin · Zhu, Xinge  
  ReAL-AD 将驾驶过程分成策略、决策和操作三个层级，让视觉语言模型辅助理解场景和形成高层决策。分层轨迹解码器把战术选择逐步转化为低层规划轨迹。  
  `Reasoning` · `Scene Understanding` · `End-to-End` · `Planning` · `Decision Making` · `VLM`
<!-- /paper:paper-fe5b1820ca14 -->

<!-- year:2024 -->

### 2024

<!-- paper:leapad -->
- **Continuously Learning, Adapting, and Improving: A Dual-Process Approach to Autonomous Driving** · **NeurIPS 2024** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html) · [Code](https://github.com/PJLab-ADG/LeapAD) · [Project](https://pjlab-adg.github.io/LeapAD/)  
  Mei, Jianbiao · Ma, Yukai · Yang, Xuemeng · Wen, Licheng · Cai, Xinyu · Li, Xin · Fu, Daocheng · Zhang, Bo · Cai, Pinlong · Dou, Min · Shi, Botian · He, Liang · Liu, Yong · Qiao, Yu  
  用分析过程积累语言化驾驶经验，再通过微调让启发式过程快速使用这些经验。论文在 CARLA 闭环中研究反思与记忆库扩张对决策的影响。  
  `LLM` · `Memory` · `Driving Agent` · `Decision Making`
<!-- /paper:leapad -->

<!-- paper:dilu -->
- **DiLu: A Knowledge-Driven Approach to Autonomous Driving with Large Language Models** · **ICLR 2024** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/93c936b9e492def9c00782cab79dbc6d-Abstract-Conference.html) · [Code](https://github.com/PJLab-ADG/DiLu) · [Project](https://pjlab-adg.github.io/DiLu/)  
  Wen, Licheng · Fu, Daocheng · Li, Xin · Cai, Xinyu · Ma, Tao · Cai, Pinlong · Dou, Min · Shi, Botian · He, Liang · Qiao, Yu  
  把交互环境、常识推理、反思和经验记忆结合成语言模型驾驶智能体。论文考察智能体如何积累并复用经验，在不同交通场景中作出驾驶决策。  
  `LLM` · `Driving Agent` · `Reasoning` · `Memory` · `Decision Making`
<!-- /paper:dilu -->

<!-- paper:drivegpt4 -->
- **DriveGPT4: Interpretable End-to-end Autonomous Driving via Large Language Model** · **IEEE Robotics and Automation Letters 2024** · [Paper](https://arxiv.org/abs/2310.01412) · [Project](https://tonyxuqaq.github.io/projects/DriveGPT4/)  
  Xu, Zhenhua · Zhang, Yujia · Xie, Enze · Zhao, Zhen · Guo, Yong · Wong, Kwan-Yee. K. · Li, Zhenguo · Zhao, Hengshuang  
  利用驾驶视频和文本问题解释自车行为，同时预测低层车辆控制信号。以驾驶领域的视觉指令数据进行微调，并在 BDD-X 上验证问答与动作解释。  
  `VLM` · `Explainability` · `End-to-End` · `Scene Understanding`
<!-- /paper:drivegpt4 -->

<!-- paper:drivelm -->
- **DriveLM: Driving with Graph Visual Question Answering** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6870_ECCV_2024_paper.php) · [Code](https://github.com/OpenDriveLab/DriveLM)  
  Chonghao Sima\* · Katrin Renz · Kashyap Chitta · Li Chen · Zhang Hanxue · Chengen Xie · Jens Beißwenger · Ping Luo · Andreas Geiger · Hongyang Li ;  
  把感知、预测与规划问答组织成图结构以表示多步驾驶推理。论文基于 nuScenes 和 CARLA 构建 DriveLM-Data，并训练能同时完成图问答与驾驶的基线智能体。  
  `VLM` · `Reasoning` · `Dataset` · `Driving Agent`
<!-- /paper:drivelm -->

<!-- paper:llada -->
- **Driving Everywhere with Large Language Model Policy Adaptation** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Li_Driving_Everywhere_with_Large_Language_Model_Policy_Adaptation_CVPR_2024_paper.html) · [Project](https://boyiliee.github.io/llada/)  
  Li, Boyi · Wang, Yue · Mao, Jiageng · Ivanovic, Boris · Veer, Sushant · Leung, Karen · Pavone, Marco  
  利用大语言模型解读当地驾驶手册，把交通规则转成适用于新环境的行为与规划建议。作者通过用户研究和真实驾驶数据评估政策适配效果。  
  `LLM` · `Traffic Rules` · `Planning` · `Reasoning`
<!-- /paper:llada -->

<!-- paper:lampilot -->
- **LaMPilot: An Open Benchmark Dataset for Autonomous Driving with Language Model Programs** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_LaMPilot_An_Open_Benchmark_Dataset_for_Autonomous_Driving_with_Language_CVPR_2024_paper.html) · [Code](https://github.com/PurdueDigitalTwin/LaMPilot)  
  Ma, Yunsheng · Cui, Can · Cao, Xu · Ye, Wenqian · Liu, Peiran · Lu, Juanwu · Abdelraouf, Amr · Gupta, Rohit · Han, Kyungtae · Bera, Aniket · Rehg, James M. · Wang, Ziran  
  从驾驶者的自然语言指令生成调用预定义驾驶原语的程序，并提出 LaMPilot-Bench 量化评估指令执行。论文比较通用语言模型处理不同驾驶任务的能力。  
  `LLM` · `Driving Agent` · `Benchmark` · `Planning`
<!-- /paper:lampilot -->

<!-- paper:lingoqa -->
- **LingoQA: Visual Question Answering for Autonomous Driving** · **ECCV 2024** · [Paper](https://arxiv.org/abs/2312.14115) · [Code](https://github.com/wayveai/LingoQA)  
  Marcu, Ana-Maria · Chen, Long · Hünermann, Jan · Karnsund, Alice · Hanotte, Benoit · Chidananda, Prajwal · Nair, Saurabh · Badrinarayanan, Vijay · Kendall, Alex · Shotton, Jamie · Arani, Elahe · Sinavski, Oleg  
  为驾驶短视频构建多类型视觉问答和基线，用于衡量模型是否准确理解场景。论文还训练了 Lingo-Judge 评价答案的真实性，并与人工评分做比较。  
  `VLM` · `Benchmark` · `Dataset` · `Scene Understanding`
<!-- /paper:lingoqa -->

<!-- paper:lmdrive -->
- **LMDrive: Closed-Loop End-to-End Driving with Large Language Models** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Shao_LMDrive_Closed-Loop_End-to-End_Driving_with_Large_Language_Models_CVPR_2024_paper.html) · [Code](https://github.com/opendilab/LMDrive) · [Project](https://hao-shao.com/projects/lmdrive.html)  
  Shao, Hao · Hu, Yuxuan · Wang, Letian · Song, Guanglu · Waslander, Steven L. · Liu, Yu · Li, Hongsheng  
  综合多模态传感器与自然语言指令，实现闭环端到端驾驶。作者公开指令跟随数据，并构建 LangAuto 基准评估复杂导航与驾驶指令。  
  `LLM` · `Driving Agent` · `End-to-End` · `Benchmark`
<!-- /paper:lmdrive -->

<!-- year:2023 -->

### 2023

<!-- paper:adapt -->
- **ADAPT: Action-aware Driving Caption Transformer** · **ICRA 2023** · [Paper](https://arxiv.org/abs/2302.00673) · [Code](https://github.com/jxbbb/ADAPT)  
  Jin, Bu · Liu, Xinyu · Zheng, Yupeng · Li, Pengfei · Zhao, Hao · Zhang, Tong · Zheng, Yuhang · Zhou, Guyue · Liu, Jingjing  
  用共享视频表示联合学习车辆控制预测与驾驶行为描述。模型为动作生成自然语言解释，论文用 BDD-X 的自动指标和人工评价检验解释质量。  
  `Explainability` · `Scene Understanding` · `End-to-End`
<!-- /paper:adapt -->

<!-- paper:gpt-driver -->
- **GPT-Driver: Learning to Drive with GPT** · **NeurIPS Workshop 2023** · [Paper](https://arxiv.org/abs/2310.01415) · [Code](https://github.com/PointsCoder/GPT-Driver)  
  Mao, Jiageng · Qian, Yuxi · Ye, Junjie · Zhao, Hang · Wang, Yue  
  将运动规划改写为语言建模任务，用文本标记表达规划输入和轨迹坐标。结合提示、推理与微调生成可解释的自车轨迹，并在 nuScenes 上评估。  
  `LLM` · `Planning` · `Reasoning` · `Explainability`
<!-- /paper:gpt-driver -->

<!-- paper:languagempc -->
- **LanguageMPC: Large Language Models as Decision Makers for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.03026) · [Project](https://sites.google.com/view/llm-mpc)  
  Sha, Hao · Mu, Yao · Jiang, Yuxuan · Chen, Li · Xu, Chenfeng · Luo, Ping · Li, Shengbo Eben · Tomizuka, Masayoshi · Zhan, Wei · Ding, Mingyu  
  让语言模型对复杂交通情形作高层决策，再把结果映射为低层控制器的参数和指令。实验涉及单车行为以及依赖交互推理的多车协作。  
  `LLM` · `Reasoning` · `Decision Making` · `Multi-Agent`
<!-- /paper:languagempc -->

<!-- paper:llm4drive -->
- **LLM4Drive: A Survey of Large Language Models for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.01043) · [Project](https://github.com/Thinklab-SJTU/Awesome-LLM4AD)  
  Yang, Zhenjie · Jia, Xiaosong · Li, Hongyang · Yan, Junchi  
  综述大语言模型在自动驾驶中的研究，讨论它们与视觉基础模型协同完成场景理解和推理的方式。文章整理该方向的研究进展、公开资源与待解决问题。  
  `Survey` · `LLM` · `VLM` · `Reasoning`
<!-- /paper:llm4drive -->

<!-- year:2019 -->

### 2019

<!-- paper:talk2car -->
- **Talk2Car: Taking Control of Your Self-Driving Car** · **EMNLP-IJCNLP 2019** · [Paper](https://aclanthology.org/D19-1215/) · [Project](https://macchina-ai.cs.kuleuven.be/)  
  Deruyttere, Thierry · Vandenhende, Simon · Grujicic, Dusan · Van Gool, Luc · Moens, Marie-Francine  
  把自然语言乘客指令与街景中所指对象配对，建立自动驾驶环境中的视觉指代数据集。论文比较相关数据集，并用视觉定位基线评估自然语言指代的难度。  
  `Dataset` · `Benchmark` · `Visual Grounding` · `Scene Understanding`
<!-- /paper:talk2car -->

<!-- category-knowledge-driven:end -->

<!-- catalog:end -->

## 交叉主题

可在 GitHub README 中用浏览器查找标题、作者、会议或以下标签。

| 主题 | 搜索标签 |
| --- | --- |
| Physical AI / 具身智能 | `Physical AI`、`Embodied Intelligence`、`Simulation` |
| LLM / VLM / VLA | `LLM`、`VLM`、`VLA`、`Driving Agent` |
| 端到端驾驶 | `End-to-End` |
| 规划与决策 | `Planning`、`Decision Making`、`Reinforcement Learning` |
| 数据集与评测 | `Dataset`、`Benchmark`、`Survey` |

## 贡献与维护

欢迎通过 PR 补充论文、修正来源或关联发表版本。仓库保存[结构化索引](data/papers.json)和[待审核候选](review/pending.json)。维护方式见[贡献说明](CONTRIBUTING.md)与[自动更新配置](docs/automation.md)。

## 参考清单

- [Awesome World Models for Autonomous Driving](https://github.com/LMD0311/Awesome-World-Model)
- [Awesome Knowledge-driven Autonomous Driving](https://github.com/PJLab-ADG/awesome-knowledge-driven-AD)

