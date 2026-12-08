# Awesome Autonomous Driving Research

面向智能驾驶研究者的开放论文索引。重点收录驾驶世界模型、知识驱动方法及其代表性数据和评测资源。一篇论文只列在一个主方向下，交叉主题用标签标记。

<!-- stats:start -->
**收录 426 篇** · 世界模型 329 篇 · 知识驱动 97 篇 · 最近更新 2026-12-08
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

<!-- paper:arxiv-2606-12783 -->
- **A Tutorial on World Models and Physical AI** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.12783)  
  Oh, Il-Seok  
  教程区分以结构化动力学进行显式推演的世界模型和通过学习表征编码预测信息的隐式世界模型，并讨论这两种范式如何用于机器人和自动驾驶等物理 AI 系统。  
  `Survey` · `Foundations` · `Physical AI`
<!-- /paper:arxiv-2606-12783 -->

<!-- paper:arxiv-2611-16579 -->
- **ActWorld-JEPA: Action-Conditioned JEPA World Models Meet Latent Planning for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.16579) · [Code](https://github.com/adept-thu/ActWorld-JEPA) · [Project](https://adept-thu.github.io/ActWorld-JEPA/)  
  Song, Ziying · Zhang, Shengkai · Jia, Caiyan · Yang, Lei · Liu, Lin · Liu, Yuchen · Liu, Ziyang · Li, Zirui · Wang, Gang · Wu, Peiliang · Wang, Li · Luo, Yadan · Lv, Chen  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征、注意力或 Transformer。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2611-16579 -->

<!-- paper:arxiv-2609-34085 -->
- **AD-E2E-JEPA: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.34085) · [Code](https://github.com/HaoranZhuExplorer/AD-E2E-JEPA)  
  Zhu, Haoran · Zhang, Wancong · LeCun, Yann · Choromanska, Anna  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自车动作或轨迹条件。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End`
<!-- /paper:arxiv-2609-34085 -->

<!-- paper:arxiv-2608-06008 -->
- **Adaptive-WAM: Quality-Guided Early-Exit Planning from Intermediate Video-Diffusion Features** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.06008)  
  Ang, Sining · Yang, Yuguang · Wang, Yan  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、扩散模型、注意力或 Transformer。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Planning` · `Diffusion`
<!-- /paper:arxiv-2608-06008 -->

<!-- paper:arxiv-2610-11060 -->
- **AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.11060) · [Project](https://afforddrive3d.github.io/)  
  Cai, Tianhui · Sun, Xinglong · Fang, Chao · Li, Zhenxin · Song, Rui · Alvarez, Jose M. · Mao, Yunxiang · Ma, Jiaqi · Liu, Langechuan  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言建模、自车动作或轨迹条件。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `VLM`
<!-- /paper:arxiv-2610-11060 -->

<!-- paper:arxiv-2611-35487 -->
- **APLaW-V2X: Asynchronous Persistent Latent Worlds for Cooperative Generative Planning** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.35487)  
  Zhao, Zhiguo · Yan, Siyi · Wu, Peitong · Hu, Xiaoxi · Chen, Kun · Zhao, Cong · Zhao, Cairong · Du, Yuchuan · Ji, Yuxiong  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2611-35487 -->

<!-- paper:arxiv-2611-36445 -->
- **Apollo World: Building Driveable Worlds at Scale** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.36445)  
  Ban, Chao · Chang, Yangyang · Cheng, Kai · Guo, Yu · Li, Baicheng · Li, Jixuan · Li, Nengjia · Li, Shuyuan · Liu, Shurui · Lu, Ruilin · Luo, Zhongchang · Song, Linwei · Su, Mai · Sun, Hao · Sun, Rihui · Sun, Xiaolin · Sun, Yufan · Wang, Aoze · Wang, Xingshuo · Wu, Dong · Yang, Huaxing · Yang, Jing · Yao, Weifeng · Yu, Jin · Yuan, Jingni · Zhang, Qishi · Zhao, Baozhu · Zhao, Mingze · Wang, Liang · Yang, Ze  
  论文建模驾驶场景的三维传感观测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2611-36445 -->

<!-- paper:arxiv-2611-21851 -->
- **AR-WAM: efficient streaming world-action modeling for autonomous driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.21851)  
  Luo, Baiting · Mishra, Shatadal · Moradipari, Ahmadreza · Ammar, Nejib  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2611-21851 -->

<!-- paper:arxiv-2610-07031 -->
- **Artemis: Geometry-Grounded Multi-Agent Driving World Models with Shared 3D State and Progressive Memory Update** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.07031) · [Project](https://liujiuming123.github.io/Artemis/)  
  Shen, Sitian · Liu, Jiuming · Liu, Mengmeng · Wang, Yian · Yang, Michael Ying · Nex, Francesco · Cheng, Hao · De Martini, Daniele · Tewari, Ayush · Kristensson, Per Ola  
  论文对交通参与者及其交互过程进行建模，摘要涉及多智能体交互。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent`
<!-- /paper:arxiv-2610-07031 -->

<!-- paper:arxiv-2607-29031 -->
- **Auto-JEPA: A Latent World Model of Continuous Intent for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.29031)  
  Yang, Jiwei · Chen, Zhengxian · Huang, Chaosheng · Li, Jun  
  论文学习驾驶环境的状态及其演化规律，摘要涉及检索增强、潜空间表征、鸟瞰图表征。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End`
<!-- /paper:arxiv-2607-29031 -->

<!-- paper:arxiv-2606-21172 -->
- **BadDreamer: Transferable Backdoor Attacks against Video World Models for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.21172)  
  Shuai, Zhe · Xie, Xiaopeng · Zeng, Yikun  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及时空建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2606-21172 -->

<!-- paper:arxiv-2611-22669 -->
- **Beyond the Camera: A Tri-Modal Driving World Model for Future RGB, Thermal, and LiDAR Forecasting in Adverse Weather** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.22669)  
  Chowdhury, Faysal Mehrab · Rahman, Md. Mahfuzur · Hasan, Ahmed Rafi · Gupta, Kishor Datta · Haque, Mohd Ariful · Shannon, Savannah  
  论文建模驾驶场景的三维传感观测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2611-22669 -->

<!-- paper:arxiv-2611-14815 -->
- **BirdDreams: Joint Perspective and BEV Video Generation for a Plausible, Reactive Driving World Model** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.14815) · [Project](https://research.nvidia.com/labs/sil/projects/birddreams/)  
  Seo, Junyoung · Seo, Jaewoo · Kim, Seungryong · Leal-Taixé, Laura · Zhang, Xiuming · Kim, Seung Wook  
  本文综述面向自动驾驶的相关研究，涉及自回归预测、鸟瞰图表征。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `BEV`
<!-- /paper:arxiv-2611-14815 -->

<!-- paper:arxiv-2608-12854 -->
- **BrainWAM: Action-Space Coordination of Semantic Priors and Predictive Dynamics for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.12854)  
  Zhan, Bing · Shang, Shuyao · Lu, Shuo · Xu, Yuan · Wang, Zhao · Wang, Yida · Zhang, Xueyang · Zhan, Kun · Gu, Jiahao  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、视觉语言建模。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Reasoning`
<!-- /paper:arxiv-2608-12854 -->

<!-- paper:arxiv-2611-11516 -->
- **Breaking survivorship bias in driving world models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.11516) · [Project](https://zihaosheng.github.io/NWM/)  
  Sheng, Zihao · Huang, Zilin · Luo, Yuhao · Wan, Zhengyang · Wang, Boyue · Ahn, Soyoung · Noyce, David A. · Chen, Sikai  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2611-11516 -->

<!-- paper:arxiv-2603-14948 -->
- **Bridging Scene Generation and Planning: Driving with World Model via Unifying Vision and Motion Representation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.14948) · [Code](https://github.com/TabGuigui/WorldDrive)  
  Gui, Xingtai · Zhang, Meijie · Yan, Tianyi · Han, Wencheng · Gong, Jiahao · Tan, Feiyang · Xu, Cheng-zhong · Shen, Jianbing  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2603-14948 -->

<!-- paper:arxiv-2611-22855 -->
- **CaFe: Causally Faithful Conditional Traffic Scenario Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.22855)  
  Tung, Steven Yu · Phoolari, Shubham Vaijanath · Lauer, Christoph · Valada, Abhinav · Peters, Steven  
  论文对交通参与者及其交互过程进行建模，摘要涉及反事实场景、自然语言指令。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent` · `Diffusion`
<!-- /paper:arxiv-2611-22855 -->

<!-- paper:arxiv-2606-27644 -->
- **CascadeOcc: Rethinking 3D Occupancy World Models with Cascaded VQ Representations** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.27644)  
  Hwang, Kyumin · Choi, Wonhyeok · Kim, Jaeyeul · Park, Jihun · Park, Daehee · Im, Sunghoon  
  论文建模道路环境的三维占据及其时序变化，摘要涉及大语言模型、自回归预测、时空占据表示。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model` · `LLM` · `Planning`
<!-- /paper:arxiv-2606-27644 -->

<!-- paper:arxiv-2606-15341 -->
- **CausalDrive: Real-time Causal World Models for Autonomous Driving** · **ECCV 2026** · [Paper](https://eccv.ecva.net/virtual/2026/poster/3753)  
  Yan, Tianyi · Zheng, Huan · Chen, Dubing · Qu, Meizhi · Shen, Yingying · Zhou, Lijun · Tu, Mingfei · Wang, Bing · Chen, Guang · Ye, Hangjun · Sun, Haiyang · Xu, Cheng-zhong · Shen, Jianbing  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及自回归预测。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2606-15341 -->

<!-- paper:arxiv-2611-32483 -->
- **CodeWAM: A Code World Action Model for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.32483)  
  Chen, Zhisheng · Wang, Jinpeng · Lou, Beicheng · Xie, Zhengwei · Wu, Hao · Qian, Rui · Wang, Kun · Wong, Vivian W. H.  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2611-32483 -->

<!-- paper:arxiv-2609-34749 -->
- **CoDrive: Cross-Vehicle World-Consistent Video Generation with Precise Trajectory Control for Cooperative Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.34749)  
  Meng, Yu · Zhao, Baining · Wu, Junta · Wang, Tengfei · Tang, Rongze · Zhang, Haiyu · Sun, Wenqiang · Gao, Chen · Chen, Zhibo · Chen, Xinlei · Li, Yong · Zhang, Xiao-Ping · Guo, Chunchao  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及多智能体交互。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Multi-View`
<!-- /paper:arxiv-2609-34749 -->

<!-- paper:arxiv-2510-12560 -->
- **CoIRL-AD: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving** · **ICML 2026** · [Paper](https://proceedings.mlr.press/v306/zheng26z.html) · [Code](https://github.com/SEU-zxj/CoIRL-AD)  
  Zheng, Xiaoji · Yang, Ziyuan · Chen, Yanhao · Peng, Yuhang · Tang, Yuanrong · Liu, Gengyuan · Chen, Bokui · Gong, Jiangtao  
  论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、模仿学习。论文讨论了在nuScenes等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `Reinforcement Learning`
<!-- /paper:arxiv-2510-12560 -->

<!-- paper:arxiv-2605-10426 -->
- **CoWorld-VLA: Thinking in a Multi-Expert World Model for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2605.10426) · [Code](https://github.com/AFARI-Research/CoWorld-VLA)  
  Huang, Minqing · Xiang, Yujiao · Liang, Zihan · Huang, Jiajie · Wang, Jingqi · Zhou, Yuheng · Xu, Zhi · Tan, Feiyang · Zhou, Hangning · Yang, Mu · Che, Gong  
  论文学习驾驶环境的状态及其演化规律，摘要涉及分步推理、视觉语言动作建模、扩散模型。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `VLA` · `Planning` · `Reasoning`
<!-- /paper:arxiv-2605-10426 -->

<!-- paper:arxiv-2611-35682 -->
- **CrashDojo: Accident-Grounded World Models as Closed-Loop Safety Examiners for Autonomous Driving Planners** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.35682) · [Code](https://github.com/HaoyunT/CrashDojo) · [Project](https://crashdojo.github.io/)  
  Jing, Bowen · Tang, Haoyun · Hao, Ruiyang · Ge, Chenchen · Zhou, Weitao · Yu, Haibao  
  论文构建面向驾驶研究的数据集或评测基准。  
  `Dataset` · `Benchmark`
<!-- /paper:arxiv-2611-35682 -->

<!-- paper:arxiv-2607-04541 -->
- **CRISP: A Spatiotemporal Camera-Radar Backbone for Driving via Forecasting-Based World-Model Pretraining** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.04541)  
  Song, Jingyu · Liu, Yi · Skinner, Katherine A.  
  论文建模驾驶场景的三维传感观测，摘要涉及鸟瞰图表征、点云表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2607-04541 -->

<!-- paper:arxiv-2608-19085 -->
- **DA-WAM: Decision-Aligned Future Latents for Driving World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.19085)  
  Zhong, Ruiguo · Chen, Xiaolong · Ma, Benshan · Zhang, Lang · Feng, Mingyue · Wang, Yaonong · Liu, Pei · Ma, Jun  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2608-19085 -->

<!-- paper:arxiv-2606-12987 -->
- **Diffusion Transformer World-Action Model for AV Scene Prediction** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.12987)  
  Sharifullin, Ruslan · Jiang, Benjamin · Chew, Kai Xi  
  论文学习驾驶环境的状态及其演化规律，摘要涉及扩散 Transformer、扩散模型、自车动作或轨迹条件。论文讨论了在nuScenes等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Planning` · `Diffusion` · `Simulation`
<!-- /paper:arxiv-2606-12987 -->

<!-- paper:arxiv-2610-16139 -->
- **Directional Pullback Regularization for Long-Horizon Rollout of Latent World Models in Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.16139)  
  Mishra, Shatadal · Moradipari, Ahmadreza · Ammar, Nejib  
  论文对交通参与者及其交互过程进行建模，摘要涉及自车动作或轨迹条件。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent`
<!-- /paper:arxiv-2610-16139 -->

<!-- paper:arxiv-2606-05645 -->
- **Discrete-WAM: Unified Discrete Vision-Action Token Editing for World-Policy Learning** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.05645)  
  Yao, Ziyang · Liu, Haochen · Jiang, Yuncheng · Zhu, Zeyu · Guo, Zibin · Wang, Jingru · Liu, Tianle · Cui, Jianwei · Yang, Kuiyuan · Xie, Hongwei · Zhao, Jingwei · Chen, Guang · Ye, Hangjun  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件、反事实场景、层级或多尺度建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2606-05645 -->

<!-- paper:arxiv-2605-21139 -->
- **Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2605.21139) · [Project](https://wuyang98.github.io/CoPhy/)  
  Wu, Yang · Meng, Qiang · Liu, Zhaojiang · Liu, Youquan · Yang, Jian · Xie, Jin  
  论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、鸟瞰图表征。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `Reinforcement Learning` · `Explainability` · `BEV`
<!-- /paper:arxiv-2605-21139 -->

<!-- paper:arxiv-2611-32029 -->
- **Do Occupancy World Models Really Follow Actions?** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.32029)  
  Bae, Jongseong · Kim, Ha Young  
  论文建模道路环境的三维占据及其时序变化，摘要涉及注意力或 Transformer。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2611-32029 -->

<!-- paper:arxiv-2611-24840 -->
- **Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.24840) · [Code](https://github.com/binayksingh/does-action-matter)  
  Singh, Binay Kumar · Lobo, Niels Da Vitoria  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自车动作或轨迹条件。论文讨论了在Cityscapes等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2611-24840 -->

<!-- paper:arxiv-2608-10386 -->
- **Dreamer-SAC: Off-Policy Learning in Latent World Models for Sample-Efficient Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.10386)  
  Li, Jiazhuo · Cao, Linjiang · Liu, Qi · Xiong, Xi  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2608-10386 -->

<!-- paper:arxiv-2603-24587 -->
- **DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.24587)  
  Yang, Pengxuan · Zheng, Yupeng · Qian, Deheng · Xing, Zebin · Zhang, Qichao · Wang, Linbo · Zhang, Yichen · Guo, Shaoyu · Xia, Zhongpu · Chen, Qiang · Han, Junyu · Xu, Lingyun · Pan, Yifeng · Zhao, Dongbin  
  论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习、自回归预测。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Diffusion` · `Reinforcement Learning` · `Explainability`
<!-- /paper:arxiv-2603-24587 -->

<!-- paper:arxiv-2609-03572 -->
- **Drive-HWM: Hierarchical World Models for Dynamic-Latent Guided Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.03572)  
  Fan, Zhaoxin · Zhang, Tianbao · Wu, Wenjun · Wang, Xiaofeng · Jin, Yeying · Zhao, Jian · Zhu, Zheng · Yan, Shuicheng  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及层级或多尺度建模。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2609-03572 -->

<!-- paper:arxiv-2601-22032 -->
- **Drive-JEPA: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2601.22032)  
  Wang, Linhan · Yang, Zichong · Bai, Chen · Zhang, Guoxiang · Liu, Xiaotong · Zheng, Xiaoyin · Long, Xiao-Xiao · Lu, Chang-Tien · Lu, Cheng  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及自监督或无监督学习、注意力或 Transformer。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Planning` · `End-to-End` · `Simulation`
<!-- /paper:arxiv-2601-22032 -->

<!-- paper:arxiv-2610-26585 -->
- **Drive2Gauss: FeedForward 4D Gaussian Reconstruction from Multimodal Generative Driving Videos** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.26585) · [Project](https://zttt04.github.io/Drive2Gauss_page/)  
  Zhao, Tong · Han, Zhiyuan · Chen, Lin · Xie, Bowen · Qiao, Yunxi · Li, Bohan · Xiao, Weiqing · Li, Gen · Han, Shu · Dai, Xuyang · Bi, Cheng · Zhao, Hao · Li, Chaojian  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2610-26585 -->

<!-- paper:arxiv-2608-16354 -->
- **DriveCache: Action-Aware Caching for Driving World Model Inference** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.16354)  
  Yang, Jianchun · Liang, Jian · Guo, Xianda · Fu, Pinhan · Peng, Yanlun · Zhang, Conglang · Huang, Wenke · Ye, Mang  
  论文学习驾驶环境的状态及其演化规律，摘要涉及扩散模型。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2608-16354 -->

<!-- paper:arxiv-2605-15116 -->
- **DriveCtrl: Conditioned Sim-to-Real Driving Video Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2605.15116)  
  Zhao, Haonan · Wang, Yiting · Chen, Jingkun · Donzella, Valentina · Bashford-Rogers, Thomas · Debattista, Kurt  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2605-15116 -->

<!-- paper:arxiv-2611-29275 -->
- **DriveOddsBench: Are Driving Video World Models Aligned with Real-World Odds?** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.29275) · [Code](https://github.com/hhjj233/DriveOddsBench) · [Project](https://hhjj233.github.io/DriveOddsBench-page/)  
  Liu, Jiaxi · Wu, Keshu · Ran, Bin · Li, Xiaopeng  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及自车动作或轨迹条件。论文讨论了在Argoverse等数据或基准上的评测。  
  `Dataset` · `Benchmark`
<!-- /paper:arxiv-2611-29275 -->

<!-- paper:arxiv-2605-05092 -->
- **Driver-WM: A Driver-Centric Traffic-Conditioned Latent World Model for In-Cabin Dynamics Rollout** · **ECCV 2026** · [Paper](https://eccv.ecva.net/virtual/2026/poster/3775)  
  Chi, Haozhuang · Qiu, Daosheng · Su, Hao · Liu, Haochen · Li, Zirui · Zhang, Haoruo · Lv, Chen  
  论文对交通参与者及其交互过程进行建模，摘要涉及潜空间表征。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent`
<!-- /paper:arxiv-2605-05092 -->

<!-- paper:arxiv-2609-22762 -->
- **DriveReferee: Geometric Safety Verdicts Need Not Be Learned for Driving World-Action Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.22762)  
  Yu, Fengcheng · Parikh, Dhruv · Ye, Junjie · Bhatt, Maulik · Vu, Thang · Vasiljevic, Igor · Guizilini, Vitor · Wang, Yue  
  论文对道路场景的视觉演化进行生成或预测。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2609-22762 -->

<!-- paper:arxiv-2611-40556 -->
- **DriveRender: Geometry-Grounded Autoregressive Generative Rendering for Driving Scenes** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.40556) · [Project](https://xujiayi777.github.io/DriveRender/)  
  Xu, Jiayi · Gu, Zekai · Zou, Yingshuang · Lu, Jiahao · Li, Ziang · Liu, Tianyu · Wang, Haiping · Wu, Wei · Yeung, Sai-Kit · Ye, Maosheng · Cao, Tongyi · Liu, Yuan  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及扩散模型、高斯溅射、自回归预测。研究目标包括用于驾驶场景复现、编辑或传感仿真。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2611-40556 -->

<!-- paper:arxiv-2610-35044 -->
- **DriveUniTok: A Unified Multimodal Tokenizer for Driving World-Action Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.35044)  
  Xu, Jingbo · Leng, Hanchao · Huang, JiaHui · Li, Hanbing · Zhao, Jingwei · Yang, Kuiyuan · Gao, Chen · Chen, Guang · Ye, Hangjun · Li, Yong  
  论文建模驾驶场景的三维传感观测，摘要涉及扩散模型、强化学习、自车动作或轨迹条件。论文讨论了在NAVSIM等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2610-35044 -->

<!-- paper:arxiv-2510-12796 -->
- **DriveVLA-W0: World Models Amplify Data Scaling Law in Autonomous Driving** · **ICLR 2026** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d70423f59c5fdd24f0dd3fa52e34623-Abstract-Conference.html)  
  Li, Yingyan · Shang, Shuyao · Liu, Weisong · Zhan, Bing · Wang, Haochen · Wang, Yuqi · Chen, Yuntao · Wang, Xiaoman · An, Yasong · Tang, Chufeng · Hou, Lu · Fan, Lue · Zhang, Zhaoxiang  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、自回归预测、鸟瞰图表征。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2510-12796 -->

<!-- paper:arxiv-2610-17903 -->
- **DriveWLA: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.17903)  
  Wang, Shuzheng · Li, Haoxuan · Li, Shengzhen · Wu, Chenxi · Sun, Yajing · Hou, Lu · Liu, Wenyu · Wang, Xinggang  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言建模、强化学习、模仿学习。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2610-17903 -->

<!-- paper:arxiv-2610-22450 -->
- **DriveWorld3D Evidence Constrained 3D World Modeling and Generative Simulation for Real-World Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.22450)  
  Wang, Wei · Wang, Yiru Veronika · Wang, Yihan · Li, Zihao · Liang, Xiaohui  
  论文搭建或改进自动驾驶仿真流程，摘要涉及高斯溅射、神经辐射场、自车动作或轨迹条件。研究目标包括用仿真场景开展规划、生成或评测。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2610-22450 -->

<!-- paper:arxiv-2611-15260 -->
- **Driving World Models Move the Camera, Not the Scene** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.15260) · [Project](https://joefeng0571.github.io/retime-compose/)  
  Feng, Yuqiao · Ao, Xiaoyu  
  论文建模驾驶场景的三维传感观测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2611-15260 -->

<!-- paper:arxiv-2601-01528 -->
- **DrivingGen: A Comprehensive Benchmark for Generative Video World Models in Autonomous Driving** · **ICLR 2026** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a940e52cc37f63cd067c52265d1701cd-Abstract-Conference.html) · [Project](https://drivinggen-bench.github.io/)  
  Zhou, Yang · Shao, Hao · Wang, Letian · Zong, Zhuofan · Li, Hongsheng · Waslander, Steven L.  
  论文构建面向驾驶研究的数据集或评测基准。  
  `Dataset` · `Benchmark`
<!-- /paper:arxiv-2601-01528 -->

<!-- paper:arxiv-2603-11041 -->
- **DynVLA: Learning World Dynamics for Action Reasoning in Autonomous Driving** · **ICML 2026** · [Paper](https://proceedings.mlr.press/v306/shang26f.html) · [Project](https://yaoyao-jpg.github.io/dynvla)  
  Shang, Shuyao · Zhan, Bing · Yan, Yunfei · Wang, Yuqi · Li, Yingyan · An, Yasong · Wang, Xiaoman · Liu, Jierui · Hou, Lu · Fan, Lue · Zhang, Zhaoxiang · Tan, Tieniu  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模。论文讨论了在NAVSIM、Bench2Drive等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `VLA` · `Reasoning`
<!-- /paper:arxiv-2603-11041 -->

<!-- paper:arxiv-2611-24171 -->
- **Efficient World-Model Planning via Physics-Guided Search Distillation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.24171)  
  Zhang, Hongyu · Hao, Xiaoshuai · Huang, Heye · Meng, Qingwen · Shi, Wenjun · Xu, Jianao · Hu, Xin · Jin, Xuanru · Zhang, Jingyi · Guo, Baicang  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2611-24171 -->

<!-- paper:arxiv-2607-13410 -->
- **Ego-Dynamics-Augmented World Model for Autonomous Driving with Zero-Shot Cross-Embodiment Adaptation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.13410)  
  Wang, Zhidong · Liang, Jingsong · Li, Zirui · Chen, Zhan · Yu, Han · Lv, Chen  
  论文学习驾驶环境的状态及其演化规律，摘要涉及鸟瞰图表征、自车动作或轨迹条件。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `BEV`
<!-- /paper:arxiv-2607-13410 -->

<!-- paper:arxiv-2603-14938 -->
- **FAR-Drive: Frame-AutoRegressive Video Generation for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.14938)  
  Li, Yaoru · Landi, Federico · Godi, Marco · Fu, Ruiju · Ma, Yufei · Sun, Muyang · Si, Heyu · Song, Mingli · Liu, Shunyu  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、自回归预测、注意力或 Transformer。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Diffusion` · `Multi-View`
<!-- /paper:arxiv-2603-14938 -->

<!-- paper:arxiv-2611-14286 -->
- **ForeseeDrive: Future-Token Conditioning for Anticipatory Generative Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.14286)  
  Wu, Shaokai · Zhou, Xunchu · Wang, Pinzhi · Dong, Bo · Hu, Yuting · Ji, Yanbiao · Li, Qiuchang · Cui, Xiao · Kong, Qi · Lu, Hongtao · Ding, Yue  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在nuScenes、NAVSIM、Bench2Drive等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2611-14286 -->

<!-- paper:arxiv-2606-31226 -->
- **ForgeDrive: Bidirectional Cross-Conditioning for Unified Visual-Action Generation in Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.31226)  
  Zhong, Xuchang · Zheng, He · Zhao, Chenxu · Lv, Tianxiong · Fan, Hangqi · Wang, Bohua · Liu, Yushan · Gao, Li · Liao, Zhihao · Luo, Leigang · Zhao, Congyang · Cai, Yang  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、自回归预测。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Diffusion`
<!-- /paper:arxiv-2606-31226 -->

<!-- paper:arxiv-2609-02688 -->
- **From Proxy Learning to Driving Decisions: A Transfer-Based Framework for Evaluating Future-Aware Autonomous Driving Planners** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.02688)  
  Wu, Yikai  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2609-02688 -->

<!-- paper:arxiv-2608-16234 -->
- **GaussianDWM++: Language-Grounded 3D Gaussian Driving World Model for Unified Scene Understanding, Editing, and Multi-Modal Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.16234)  
  Deng, Tianchen · Chen, Xuefeng · Wu, Shuang · Chen, Qu · Zhu, Jiajun · Dai, Bo · Yang, Jianfei · Wang, Hesheng  
  GaussianDWM++ 将视觉语言基础模型的特征蒸馏到三维高斯图元，对齐高斯世界标记与图像表征，用同一表示支持场景理解、语言推理、可控四维编辑和多模态生成。  
  `Scene Generation` · `Knowledge Representation` · `4D Reconstruction` · `VLM`
<!-- /paper:arxiv-2608-16234 -->

<!-- paper:arxiv-2512-23180 -->
- **GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_GaussianDWM_3D_Gaussian_Driving_World_Model_for_Unified_Scene_Understanding_CVPR_2026_paper.html) · [Code](https://github.com/dtc111111/GaussianDWM)  
  Deng, Tianchen · Chen, Xuefeng · Chen, Yi · Chen, Qu · Xu, Yuyao · Yang, Lijin · Xu, Le · Zhang, Yu · Zhang, Bo · Huang, Wuxiong · Wang, Hesheng  
  论文建模驾驶场景的三维传感观测，摘要涉及视觉语言建模、大语言模型。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model` · `VLM` · `LLM`
<!-- /paper:arxiv-2512-23180 -->

<!-- paper:arxiv-2605-07326 -->
- **GEM: Generating LiDAR World Model via Deformable Mamba** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_GEM_Generating_LiDAR_World_Model_via_Deformable_Mamba_CVPR_2026_paper.html) · [Code](https://github.com/wuyang98/GEM)  
  Wu, Yang · Liu, Zhaojiang · Meng, Qiang · Liu, Youquan · Weng, Renliang · Qian, Jianjun · Yang, Jian · Xie, Jin  
  论文建模驾驶场景的三维传感观测，摘要涉及鸟瞰图表征、点云表示、反事实场景。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2605-07326 -->

<!-- paper:arxiv-2611-38965 -->
- **GenLPO: Generation-Informed Local Preference Optimization for Driving World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.38965)  
  Kuang, Xunheng · Tian, Zongshun · Yuan, Mengfan · Cao, Congqi · Yu, Yating · Liu, Changfeng · He, Lei  
  论文对道路场景的视觉演化进行生成或预测。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2611-38965 -->

<!-- paper:arxiv-2611-41524 -->
- **GenOne: Generate Once, Render Multiple Views for Multi-Camera Driving Video Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.41524) · [Project](https://lty2226262.github.io/genone/)  
  Liu, Tianyu · Luo, Kunming · Xiong, Weitao · Zou, Yingshuang · Lu, Jiahao · Xu, Jiayi · Gu, Zekai · Wang, Haiping · Wu, Wei · Ye, Maosheng · Cao, Tongyi · Liu, Yuan · Tan, Ping  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及跨视角一致性建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Multi-View`
<!-- /paper:arxiv-2611-41524 -->

<!-- paper:arxiv-2607-04500 -->
- **Geographic Diversity Beats Data Volume for Cross-Domain Generalization in Zero-Label JEPA Driving World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.04500)  
  Jaiswal, Santosh  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。论文讨论了在Argoverse、nuPlan等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2607-04500 -->

<!-- paper:arxiv-2611-33693 -->
- **GeoTex: Geometry-as-Texture Encoding and History-Grounded 4D Occupancy Forecasting** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.33693)  
  Guo, Shijun · Yang, Yaming · Xu, Haoran · Zhao, Wei · Guan, Ziyu · Xu, Cai · Peng, Peixi  
  论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2611-33693 -->

<!-- paper:arxiv-2608-23486 -->
- **GeoWAM: Visual Geometry World Action Models for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.23486)  
  Lu, Yiren · Ye, Xin · Liu, Jiaming · Jacobson, Philip · Yao, Jin · Chen, Yi-chung · Merino, Liam · Kurra, Dhruva Dixith · Cai, Min · Lampo, Tom · Yin, Yu · Guo, Danhua · Yaman, Burhan  
  论文对道路场景的视觉演化进行生成或预测。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2608-23486 -->

<!-- paper:arxiv-2610-07381 -->
- **GeoWM: Efficient Direct World Modeling in Explicit Geometry** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.07381)  
  Noori, Mehrdad · Wu, Guile · Hosseini, Sam · Bai, Dongfeng  
  论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2610-07381 -->

<!-- paper:arxiv-2607-17521 -->
- **GeoWorldAD: Geometry World Action Model for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.17521)  
  Zhang, Songyan · Tian, Jinyuan · Li, Hanbing · Liu, Daqi · Chen, Hao · Huang, Wenhui · Li, Fang · Chen, Guang · Ye, Hangjun · Chen, Long · Yang, Kuiyuan · Lv, Chen  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及层级或多尺度建模。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Planning`
<!-- /paper:arxiv-2607-17521 -->

<!-- paper:arxiv-2606-16274 -->
- **GraphWorld: Long-Horizon Planning with World Models for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.16274)  
  Song, Ziying · Jia, Caiyan · Liu, Lin · Yang, Lei · Zhang, Shengkai · Jia, Feiyang · Zhao, Fengda · Wu, Peiliang · Xu, Shaoqing · Lv, Chen · Luo, Yadan  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及注意力或 Transformer。论文讨论了在nuScenes、Bench2Drive等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2606-16274 -->

<!-- paper:arxiv-2611-07912 -->
- **GuidedWAM: Training-Free Energy Guidance for World Action Models in Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.07912)  
  Su, Xiyan · Schäfer, Finn Rasmus · Lim, Hojun · Diermeyer, Frank · Betz, Johannes · Lienkamp, Markus  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2611-07912 -->

<!-- paper:arxiv-2605-19631 -->
- **HEAT: Heterogeneous End-to-End Autonomous Driving via Trajectory-Guided World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2605.19631)  
  Cho, Hoonhee · Lee, Giwon · Kang, Jae-Young · Yang, Hyemin · Park, Heejun · Yoon, Kuk-Jin  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2605-19631 -->

<!-- paper:arxiv-2609-28931 -->
- **HelloWorld: Towards Practical Applications of Generative Driving World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.28931) · [Project](https://helloworld-4d.github.io)  
  Lu, Fan · Wang, Hanshi · Wang, Zijing · Feng, Quan · Wang, Zhi · Chen, Shijie · Zeng, Xianming · Zhang, Yujian · Wang, Jiazhe · Zha, Xin · Wang, Kai · Zhao, Zhijie · Zhu, Lin · Yang, Tianyi · Xu, Yucheng · Ji, Tao · Zhang, Haodong · Zhang, Zhipeng · Peng, Peixi · Chen, Guang · Liu, Xingliang · Yang, Lei · Xu, Jianyun  
  论文建模驾驶场景的三维传感观测，摘要涉及跨视角一致性建模、道路地图或三维布局、反事实场景。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2609-28931 -->

<!-- paper:arxiv-2604-28196 -->
- **HERMES++: Toward a Unified Driving World Model for 3D Scene Understanding and Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2604.28196) · [Project](https://h-embodvis.github.io/HERMESV2/)  
  Zhou, Xin · Liang, Dingkang · Chen, Xiwu · Tan, Feiyang · Zhang, Dingyuan · Zhao, Hengshuang · Bai, Xiang  
  论文学习驾驶环境的状态及其演化规律，摘要涉及大语言模型。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `LLM`
<!-- /paper:arxiv-2604-28196 -->

<!-- paper:arxiv-2608-11601 -->
- **How Can Driving World Models Do Counterfactual Prediction?** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.11601)  
  Zhang, Jiaru · Cui, Can · Xu, Yi · Ye, Xin · Zhang, Ruqi · Wang, Ziran  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自车动作或轨迹条件、反事实场景。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Simulation` · `Counterfactuals`
<!-- /paper:arxiv-2608-11601 -->

<!-- paper:arxiv-2607-20988 -->
- **HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.20988)  
  Yu, Quanfu · Wu, Xian · Xu, Hao · Ma, Liulong  
  论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `VLA`
<!-- /paper:arxiv-2607-20988 -->

<!-- paper:arxiv-2611-28779 -->
- **Imagine Smarter, Drive Faster: Efficient World Modeling for Decision-Aware Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.28779) · [Code](https://github.com/MoyangSensei/FastWorld)  
  Jia, Feiyang · Liu, Lin · Bao, Zhicheng · Jia, Caiyan · Song, Ziying · Zhang, Shengkai · Han, Lina · Zhao, Yan · Hao, Xiaoshuai  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2611-28779 -->

<!-- paper:arxiv-2610-14544 -->
- **InfraWorld: Motion-Aware World Modeling for Roadside 4D Occupancy Forecasting** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.14544)  
  Wang, Songkai · Bai, Xiaokai · Yang, Lei · Shen, Hui-liang  
  论文建模道路环境的三维占据及其时序变化，摘要涉及鸟瞰图表征、时空占据表示。论文讨论了在Occ3D等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2610-14544 -->

<!-- paper:arxiv-2611-41523 -->
- **Interpreting Driving World Models with Spatial Block-Sparse Features** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.41523)  
  Tao, Yide · Liu, Yichen · Cai, Weize · Shao, Maple · Willaton, Matthew · Harandi, Mehrtash · Vu, Hai L. · Dong, Yongqi  
  论文重建驾驶场景并支持视角变化下的渲染。论文讨论了在NAVSIM等数据或基准上的评测。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2611-41523 -->

<!-- paper:arxiv-2607-10781 -->
- **Is Energy Guidance All You Need? Training-Free Norm Injection for Driving World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.10781)  
  Su, Xiyan · Diermeyer, Frank · Lienkamp, Markus  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及反事实场景。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `End-to-End` · `Diffusion` · `Counterfactuals`
<!-- /paper:arxiv-2607-10781 -->

<!-- paper:arxiv-2603-07264 -->
- **Kinematics-Aware Latent World Models for Data-Efficient Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.07264)  
  Li, Jiazhuo · Cao, Linjiang · Liu, Qi · Xiong, Xi  
  论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习、潜空间表征。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2603-07264 -->

<!-- paper:arxiv-2511-21256 -->
- **LaGen: Towards Autoregressive LiDAR Scene Generation** · **ECCV 2026** · [Paper](https://eccv.ecva.net/virtual/2026/poster/4888) · [Code](https://github.com/szzhou88/LaGen)  
  Zhou, Sizhuo · Jia, Xiaosong · Zhang, Fanrui · Li, Junjie · Zhang, Juyong · Feng, Yukang · Sun, Jianwen · Wong, Songbur · You, Junqi · Yan, Junchi  
  论文建模驾驶场景的三维传感观测，摘要涉及自回归预测。论文讨论了在nuScenes等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2511-21256 -->

<!-- paper:arxiv-2611-38945 -->
- **LandV: Multimodal World Modeling for Autonomous Driving via Modality-Aligned Asymmetric Dual-Stream Architecture** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.38945)  
  Feng, Jiasong · Liu, Chen · Zhang, Zhanjie · Li, Yimeng · Zhou, Mofan · Zhan, Kun · Wang, Qilong  
  论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。论文讨论了在nuScenes等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `LiDAR`
<!-- /paper:arxiv-2611-38945 -->

<!-- paper:arxiv-2603-09086 -->
- **Latent World Models for Automated Driving: A Unified Taxonomy, Evaluation Framework, and Open Challenges** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.09086)  
  Zeng, Rongxiang · Dong, Yongqi  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、离散标记化。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2603-09086 -->

<!-- paper:arxiv-2611-10632 -->
- **Latent-WAM++: Shaping World and Action Representations for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.10632)  
  Zhang, Yichen · Zheng, Yupeng · Wang, Linbo · Yang, Pengxuan · Xing, Zebin · Wang, Junli · Li, Shiwei · Liu, Kangwei · Ren, Fan · Zhang, Qichao · Pan, Yifeng · Tao, Ji · Zhao, Dongbin  
  论文学习驾驶环境的状态及其演化规律。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End`
<!-- /paper:arxiv-2611-10632 -->

<!-- paper:arxiv-2603-24581 -->
- **Latent-WAM: Latent World Action Modeling for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.24581) · [Code](https://github.com/yukki555/Latent-WAM)  
  Wang, Linbo · Zheng, Yupeng · Chen, Qiang · Li, Shiwei · Zhang, Yichen · Xing, Zebin · Zhang, Qichao · Li, Xiang · Qian, Deheng · Yang, Pengxuan · Dong, Yihang · Hao, Ce · Ye, Xiaoqing · Han, Junyu · Pan, Yifeng · Zhao, Dongbin  
  论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2603-24581 -->

<!-- paper:arxiv-2611-22880 -->
- **Learning Agent-Centric Vision-Language-Action World Models for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.22880) · [Project](https://agentworld-ad.github.io/)  
  Wang, Guoqing · Tang, Pin · Ren, Xiangxuan · Ma, Chao  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及视觉语言动作建模、强化学习、潜空间表征。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `VLA` · `Planning` · `Reasoning`
<!-- /paper:arxiv-2611-22880 -->

<!-- paper:arxiv-2611-24876 -->
- **Learning to Interact in Multi-Agent Self-Play for Controllable Autonomous Driving Scenario Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.24876)  
  Yalcinkaya, Beyazit · Pronovost, Ethan · Naumann, Maximilian · Vazquez-Chanlatte, Marcell  
  论文对交通参与者及其交互过程进行建模，摘要涉及多智能体交互。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent` · `Long Tail`
<!-- /paper:arxiv-2611-24876 -->

<!-- paper:arxiv-2607-11964 -->
- **LIDAR-AD: A Decoder-Free Latent-Interaction Dreamer with Action-Residual Chains for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.11964)  
  Liu, Yongzhi · Xiao, Yang · Cao, Zhong · Kang, Zeng · Zhang, Sunan · Dong, Zhaozhi · Yu, Guojun · Zhuang, Weichao  
  论文建模驾驶场景的三维传感观测，摘要涉及潜空间表征。论文讨论了在nuPlan等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2607-11964 -->

<!-- paper:arxiv-2511-16049 -->
- **LiSTAR: Ray-Centric World Models for 4D LiDAR Sequences in Autonomous Driving** · **ECCV 2026** · [Paper](https://eccv.ecva.net/virtual/2026/poster/5672) · [Code](https://github.com/ocean-luna/LiSTAR)  
  Liu, Pei · Wang, Songtao · Zhang, Lang · Peng, Xingyue · Lyu, Yuandong · Deng, Jiaxin · Lu, Songxin · Ma, Weiliang · Zhang, Xueyang · Zhan, Yifei · Lang, XianPeng · Ma, Jun  
  论文建模驾驶场景的三维传感观测，摘要涉及点云表示。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2511-16049 -->

<!-- paper:arxiv-2609-03225 -->
- **Long-Horizon Consistent and Interaction-Aware World Models for Multi-Style End-to-End Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.03225)  
  Han, Yuxuan · Wu, Kunyuan · Yang, Liyunong · Wang, Zilu · Jiang, Cansen · Xiao, Yi · Hu, Liang  
  论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、注意力或 Transformer。论文讨论了在Bench2Drive等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `End-to-End` · `Explainability`
<!-- /paper:arxiv-2609-03225 -->

<!-- paper:arxiv-2606-31209 -->
- **Long-term Traffic Simulation via Structured Autoregressive Modeling** · **ECCV 2026** · [Paper](https://eccv.ecva.net/virtual/2026/poster/5085)  
  Xiao, Lingyu · Feng, Zexin · Yan, Xintao  
  论文对交通参与者及其交互过程进行建模，摘要涉及大语言模型、自回归预测。论文讨论了在Waymo Open等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `LLM`
<!-- /paper:arxiv-2606-31209 -->

<!-- paper:arxiv-2607-14005 -->
- **M$^\\text{4}$World: A Multi-view Multimodal Driving World Model for Interactive Object Manipulation and Minute-long Streaming** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.14005)  
  Cheng, Ke · Ye, Hanqiao · Shi, Lei · Liu, Yahui · Shen, Yunhan · Dong, Jingtao · Wang, Zhenke · Ao, Wenxuan · Xu, Weixiang · Huang, Kaining · Shen, Shuhan  
  论文学习驾驶环境的状态及其演化规律，摘要涉及点云表示。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Multi-View` · `LiDAR` · `Long Tail`
<!-- /paper:arxiv-2607-14005 -->

<!-- paper:arxiv-2601-09452 -->
- **MAD: Motion Appearance Decoupling for efficient Driving World Models** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Rahimi_MAD_Motion_Appearance_Decoupling_for_efficient_Driving_World_Models_CVPR_2026_paper.html) · [Project](https://vita-epfl.github.io/MAD-World-Model/)  
  Rahimi, Ahmad · Gerard, Valentin · Zablocki, Eloi · Cord, Matthieu · Alahi, Alexandre  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Diffusion`
<!-- /paper:arxiv-2601-09452 -->

<!-- paper:arxiv-2405-14475 -->
- **MagicDrive3D: Controllable 3D Generation for Any-View Rendering in Street Scenes** · **WACV 2026** · [Paper](https://openaccess.thecvf.com/content/WACV2026/html/Gao_MagicDrive3D_Controllable_3D_Generation_for_Any-View_Rendering_in_Street_Scenes_WACV_2026_paper.html) · [Project](https://flymin.github.io/magicdrive3d)  
  Gao, Ruiyuan · Chen, Kai · Li, Zhihao · Hong, Lanqing · Li, Zhenguo · Xu, Qiang  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及高斯溅射。研究目标包括用于驾驶场景复现、编辑或传感仿真。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2405-14475 -->

<!-- paper:arxiv-2611-22691 -->
- **Making the World React Realistically: A Closed-Loop Interactive World Model for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.22691)  
  Hu, Jia · Chang, Yang · Wang, Panqu · Fu, Zhijun · Liu, Chang · Yu, Changjian · Lai, Jintao  
  论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习、反事实场景、多智能体交互。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Long Tail`
<!-- /paper:arxiv-2611-22691 -->

<!-- paper:arxiv-2610-13409 -->
- **ManeuverFlow: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.13409) · [Code](https://github.com/wyh-autonomy/maneuverflow)  
  Wei, Yuhao · Chen, Yong · Yang, Chen · Wang, Yingchen · Ouyang, Delin · Qi, Lingfeng · Lan, Qi · Zhang, Zhanhua · Li, Jie · Li, Guofa  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及高斯溅射。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2610-13409 -->

<!-- paper:arxiv-2609-20377 -->
- **MM-Future: Multi-Mode Joint World-Action Modeling for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.20377)  
  Liu, Shuai · Gong, Hechangle · Jiang, Hao · He, Runlin · Zhan, Junxiang · Huang, Kai · Yang, Sheng · Ren, Shaoqing  
  论文学习驾驶环境的状态及其演化规律，摘要涉及扩散 Transformer、注意力或 Transformer。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2609-20377 -->

<!-- paper:arxiv-2610-23423 -->
- **Momentum: Persistent Dynamics for Video World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.23423)  
  Savov, Nedko · Ailuro, Stefan Maria · Paudel, Danda Pani · Du, Yilun · Wang, Xi · Van Gool, Luc  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及点云表示。论文讨论了在CARLA等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2610-23423 -->

<!-- paper:arxiv-2609-33737 -->
- **MomWorld: Momentum-Aware Latent World Model for Long-Horizon Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.33737)  
  Song, Ziying · Zhang, Shengkai · Yang, Lei · Chi, Haozhuang · Liu, Yuchen · Su, Jiangtao · Liu, Lin · Liu, Ziyang · Lv, Chen  
  论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征。论文讨论了在nuScenes、NAVSIM、Bench2Drive等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Planning`
<!-- /paper:arxiv-2609-33737 -->

<!-- paper:arxiv-2610-14871 -->
- **MORE: Learning Motion-Oriented Registers for Driving World Models and Planning** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.14871)  
  Gu, Yingdong · Wang, Haoyu · Yan, Shaocheng · Zhao, Zhenjun · Han, Hao · Shi, Pengcheng · Li, Xianfei · Tan, Qinghua · Liao, Wenlong · He, Tao · Li, Jiayuan · Peng, Pai  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2610-14871 -->

<!-- paper:arxiv-2606-13840 -->
- **Multi-Agent Embodied Autonomous Driving (MAEAD): From V2X Information Exchange to Shared World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.13840) · [Code](https://github.com/dl-m9/Multi-Agent-Embodied-Autonomous-Driving)  
  Hu, Senkang · Fang, Zhengru · Tao, Yihang · Fang, Zihan · Deng, Yiqin · Fang, Yuguang  
  论文对交通参与者及其交互过程进行建模，摘要涉及多智能体交互。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2606-13840 -->

<!-- paper:arxiv-2608-04412 -->
- **muSync-GS: Physics-Synchronized Driving Video Synthesis for Weather and Geometric Road Hazards** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.04412)  
  Chen, Yang · Zhu, Yicheng · Li, Tao · Bian, Zilin  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2608-04412 -->

<!-- paper:arxiv-2606-03159 -->
- **NVIDIA OmniDreams: Real-Time Generative World Model for Closed-Loop Autonomous Vehicle Simulation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.03159)  
  Basant, Aarti · Kar, Amlan · Paschalidou, Despoina · Wei, Fangyin · Ferroni, Francesco · Cobo, Guillermo Garcia · Turki, Haithem · Ling, Huan · Seo, Jaewoo · Lucas, James · Wu, Jay Zhangjie · Wang, Jialiang · Lorraine, Jonathan · Gao, Jun · He, Kai · Tothova, Katarina · Xie, Kevin · Tyszkiewicz, Michal · Wu, Qi · de Lutio, Riccardo · Li, Ruilong · Fidler, Sanja · Kim, Seung Wook · Shen, Tianchang · Cao, Tianshi · Pfaff, Tobias · Lew, William · Wu, Xindi · Ren, Xuanchi · Lu, Yifan · Zhang, Yuxuan · Gojcic, Zan · Wang, Zian  
  论文搭建或改进自动驾驶仿真流程，摘要涉及扩散模型、自车动作或轨迹条件。研究目标包括用仿真场景开展规划、生成或评测。  
  `Simulation` · `Generative World Model` · `Diffusion`
<!-- /paper:arxiv-2606-03159 -->

<!-- paper:arxiv-2610-17688 -->
- **OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.17688)  
  Huang, Qihang · Huang, Wenhui · Chua, Collister · Fang, Shiyu · Chen, Zhan · Zhang, Songyan · Wang, Zhidong · Tian, Daiying · Lv, Chen  
  论文建模道路环境的三维占据及其时序变化，摘要涉及流匹配。论文讨论了在nuScenes、Bench2Drive等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2610-17688 -->

<!-- paper:arxiv-2606-17536 -->
- **OmniDrive: An LLM-Choreographed Multi-Agent World Model with Unified Latent Co-Compression for Multi-View Driving Video Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.17536)  
  Meng, Zijie · Liu, Yufei · Ma, Chengqian · Li, Zhiyu · Liu, Jiyuan · Nie, Wenhua · Wei, Bingcai · Chen, Shuqin · Xu, Weichen · Yuan, Jiquan · Zhang, Miao  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及大语言模型、多智能体交互。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `LLM` · `Multi-View`
<!-- /paper:arxiv-2606-17536 -->

<!-- paper:arxiv-2611-32473 -->
- **OmniPersist: Persistent Dynamic World Modeling via Coupled Panoramic Evolution** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.32473) · [Project](https://omnipersist.github.io/)  
  Zhang, Zhilu · Liu, Xiaoyu · Liu, Wenxi · He, Shengfeng  
  论文学习驾驶环境的状态及其演化规律，摘要涉及扩散模型。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Diffusion`
<!-- /paper:arxiv-2611-32473 -->

<!-- paper:arxiv-2611-30007 -->
- **One Latent World for Heterogeneous LiDARs: A Scan Pattern Agnostic 4D World Model via Direct Ray Decoding** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.30007) · [Project](https://minwoo0611.github.io/OneLatentWorld)  
  Jung, Minwoo · Lee, Dongjae · Lee, DongGuw · Park, Yeong Sang · Fallon, Maurice · Kim, Ayoung  
  论文学习驾驶环境的状态及其演化规律，摘要涉及扩散 Transformer、点云表示、注意力或 Transformer。论文讨论了在nuScenes、KITTI等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `LiDAR`
<!-- /paper:arxiv-2611-30007 -->

<!-- paper:arxiv-2607-15898 -->
- **Orbis 2: A Hierarchical World Model for Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.15898) · [Project](https://lmb-freiburg.github.io/orbis2.github.io/)  
  Mittal, Sudhanshu · Mousakhan, Arian · Galesso, Silvio · Farid, Karim · Dienert, Johannes · Sahay, Rajat · Ali, Muhammad · Brox, Thomas  
  论文学习驾驶环境的状态及其演化规律，摘要涉及反事实场景、层级或多尺度建模。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Counterfactuals`
<!-- /paper:arxiv-2607-15898 -->

<!-- paper:arxiv-2610-35850 -->
- **OSWAM: An Effective World Action Model with One-Step Action Generation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.35850)  
  Zhang, Guowen · Chen, Liyi · Hu, Xu · Wang, Pengfei · Chen, Jingfan · He, Chenhang · Zhang, Lei  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `Diffusion`
<!-- /paper:arxiv-2610-35850 -->

<!-- paper:arxiv-2606-30421 -->
- **OWMDrive: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.30421)  
  Cheng, Junjie · Song, Ruiqi · Wu, Ye · Zeng, Nanxing · Li, Ximiao · Ai, Yunfeng  
  论文建模道路环境的三维占据及其时序变化，摘要涉及扩散模型。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model` · `Planning` · `End-to-End` · `Diffusion`
<!-- /paper:arxiv-2606-30421 -->

<!-- paper:arxiv-2611-19857 -->
- **PanDWM: Panoramic 4D Driving World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.19857) · [Project](https://aigeeksgroup.github.io/PanDWM/)  
  Sun, Jiajun · Zhang, Zeyu · Ren, Zeyu · Jiang, Guangfeng · Zhao, Yang · Tang, Hao  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2611-19857 -->

<!-- paper:arxiv-2610-23537 -->
- **PanoBench: A Panoptic Occupancy Prediction Benchmark for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.23537) · [Code](https://github.com/fengyi233/PanoBench) · [Project](https://mias.group/PanoBench/)  
  Feng, Yi · Guo, Zizhan · E, Junwu · Ma, Yu · Zhang, Mengtan · Wu, Jin · Ye, Wei · Wang, Hanli · Chen, Qijun · Wang, Danwei · Fan, Rui  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及时空占据表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `Dataset` · `Benchmark` · `Occupancy`
<!-- /paper:arxiv-2610-23537 -->

<!-- paper:arxiv-2609-37970 -->
- **PhysWAM: Physically Consistent World Action Model for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.37970)  
  Parikh, Dhruv · Yu, Fengcheng · Gao, Quankai · Yang, Jiawei · Ye, Junjie · Bhatt, Maulik · Vu, Thang · Ochoa, Charles · McAllister, Rowan · Vasiljevic, Igor · Kannan, Rajgopal · Prasanna, Viktor · Guizilini, Vitor · Wang, Yue  
  论文建模驾驶场景的三维传感观测，摘要涉及自车动作或轨迹条件、注意力或 Transformer。论文讨论了在NAVSIM等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2609-37970 -->

<!-- paper:arxiv-2606-06014 -->
- **PLAN-S: Bridging Planning with Latent Style Dynamics for Autonomous Driving World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.06014)  
  Qiu, Xiaoyun · He, Jingtao · Chen, Yijie · Huang, Yusong · Wang, Haotian · Wang, Yixuan · Zheng, Xinhu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2606-06014 -->

<!-- paper:arxiv-2610-11382 -->
- **PlanWAM: Planning-Shaped Future Representations for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.11382)  
  Xu, Jinchang · Yu, Hongda · Dong, Fengwei · Huang, Wenhui · Wei, Xi · Liu, Yongzhi · Zhang, Sunan · Wang, Jirao · Lv, Chen · Li, Bingbing · Yin, Guodong · Zhuang, Weichao  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2610-11382 -->

<!-- paper:arxiv-2512-17897 -->
- **RadarGen: Automotive Radar Point Cloud Generation from Cameras** · **ECCV 2026** · [Paper](https://eccv.ecva.net/virtual/2026/poster/4188) · [Project](https://radargen.github.io/)  
  Borreda, Tomer · Ding, Fangqiang · Fidler, Sanja · Huang, Shengyu · Litany, Or  
  论文建模驾驶场景的三维传感观测，摘要涉及扩散模型、点云表示。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model` · `Diffusion` · `Multi-View`
<!-- /paper:arxiv-2512-17897 -->

<!-- paper:arxiv-2602-20685 -->
- **RAYNOVA: Scale-Temporal Autoregressive World Modeling in Ray Space** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_RAYNOVA_Scale-Temporal_Autoregressive_World_Modeling_in_Ray_Space_CVPR_2026_paper.html) · [Project](https://raynova-ai.github.io/)  
  Xie, Yichen · Peng, Chensheng · Abdelfattah, Mazen · Hu, Yihan · Yang, Jiezhi · Higgins, Eric · Brigden, Ryan · Tomizuka, Masayoshi · Zhan, Wei  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2602-20685 -->

<!-- paper:arxiv-2611-20011 -->
- **ReactBench-AD: Do Driving VLAs and World-Action Models React to Imminent Hazards in Their Path?** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.20011)  
  Theodoridis, Nikos · Mohandas, Reenu · Sharma, Sushil · Hogan, Ciarán · Sistu, Ganesh · Scanlan, Anthony · Brophy, Tim · Eising, Ciarán  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及视觉语言动作建模、反事实场景。研究目标包括用统一任务与数据条件比较相关模型。  
  `Dataset` · `Benchmark` · `VLA` · `Long Tail`
<!-- /paper:arxiv-2611-20011 -->

<!-- paper:arxiv-2606-14058 -->
- **ReactSim-Bench: Benchmarking Reactive Behavior World Model Simulation in Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.14058)  
  Zhang, Zhiyuan · Peng, Yanlun · Zhang, Jianing · Guo, Xianda · Huang, Zehan · Liu, Haoran · Li, Qifeng · Zhang, Shaofeng · Jia, Xiaosong · Yan, Junchi  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及扩散模型、注意力或 Transformer。研究目标包括用统一任务与数据条件比较相关模型。  
  `Dataset` · `Benchmark` · `Planning` · `Diffusion` · `Simulation`
<!-- /paper:arxiv-2606-14058 -->

<!-- paper:arxiv-2609-33854 -->
- **ReDrive: Shaping Representations with World Modeling for End-to-End Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.33854)  
  Zhu, Yueting · Chen, Shaoyu · Song, Yuehao · Sun, Hui · Zhang, Qian · Liu, Wenyu · Wang, Xinggang  
  论文学习驾驶环境的状态及其演化规律。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2609-33854 -->

<!-- paper:arxiv-2611-22998 -->
- **Residual-Guided Lightweight Reinforcement Learning for Risk-Aware Trajectory Selection with a Frozen World Model** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.22998)  
  Wu, Jiaqi · Dong, Yongqi · Zhong, Yijie · Shao, Maple · Tao, Yide · Cai, Linsen · Cai, Weize · Vu, Hai L. · Hernandez, Alvaro Garcia  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习。论文讨论了在nuScenes等数据或基准上的评测。  
  `Planning` · `Decision Making` · `Reinforcement Learning`
<!-- /paper:arxiv-2611-22998 -->

<!-- paper:arxiv-2602-10884 -->
- **ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving** · **ICLR 2026** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0b6df1a973b82b3cf7fadca6c387ae5a-Abstract-Conference.html) · [Code](https://github.com/mengtan00/ResWorld.git)  
  Zhang, Jinqing · Fu, Zehua · Xu, Zelin · Dai, Wenying · Liu, Qingjie · Wang, Yunhong  
  论文学习驾驶环境的状态及其演化规律，摘要涉及鸟瞰图表征。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Planning` · `End-to-End` · `BEV`
<!-- /paper:arxiv-2602-10884 -->

<!-- paper:arxiv-2510-19195 -->
- **Rethinking Driving World Model as Synthetic Data Generator for Perception Tasks** · **ICLR 2026** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/db6caae0f83e45e454e2215f07e7c5af-Abstract-Conference.html) · [Project](https://wm-research.github.io/Dream4Drive/)  
  Zeng, Kai · Wu, Zhanqian · Xiong, Kaixin · Wei, Xiaobao · Guo, Xiangyu · Zhu, Zhenxin · Ho, Kalok · Zhou, Lijun · Zeng, Bohan · Lu, Ming · Sun, Haiyang · Wang, Bing · Chen, Guang · Ye, Hangjun · Zhang, Wentao  
  论文学习驾驶环境的状态及其演化规律。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2510-19195 -->

<!-- paper:arxiv-2609-39245 -->
- **ReWAM: Reciprocal World Action Models for Interactive Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.39245)  
  Ma, Benshan · Liu, Pei · Zhong, Ruiguo · Zhang, Lang · Feng, Mingyue · Wang, Yaonong · Ma, Jun  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及流匹配、层级或多尺度建模。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2609-39245 -->

<!-- paper:arxiv-2606-27504 -->
- **ReWorld: Representation Learning for World Action Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.27504)  
  Xia, Tianze · Zhou, Lijun · Xiong, Kaixin · Yao, Jingfeng · Zhu, Zhenxin · Sun, Haiyang · Wang, Bing · Chen, Guang · Liu, Wenyu · Ye, Hangjun · Wang, Xinggang  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及强化学习。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2606-27504 -->

<!-- paper:arxiv-2611-13790 -->
- **RiSE-Drive: Risk-Sensitive Long-Horizon Candidate Evaluation for End-to-End Autonomous Driving** · **ACM MM 2026** · [Paper](https://arxiv.org/abs/2611.13790)  
  Zhao, Yu · Duan, Hongyi · Yin, Ming · Zhang, Hongyuan · Yang, Fan · Wang, Hongzhi · Liang, Xiubo  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2611-13790 -->

<!-- paper:arxiv-2602-23259 -->
- **Risk-Aware World Model Predictive Control for Generalizable End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2602.23259)  
  Sun, Jiangxin · Xue, Feng · Long, Teng · Liu, Chang · Hu, Jian-Fang · Zheng, Wei-Shi · Sebe, Nicu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及模型预测控制。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-2602-23259 -->

<!-- paper:arxiv-2609-36851 -->
- **RoXDrive: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.36851)  
  Lin, Hongbin · Zheng, Chaoda · Yang, Yiming · Li, Xiangyu · Chen, Shijia · Deng, Jinhao · Chen, Kangjie · Zhang, Dongbin · Feng, Jie · Zhang, Yu · Liu, Xianming · Cui, Shuguang · Wang, Boyang · Li, Zhen  
  论文对交通参与者及其交互过程进行建模，摘要涉及强化学习。论文讨论了在nuScenes等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `End-to-End` · `Reinforcement Learning`
<!-- /paper:arxiv-2609-36851 -->

<!-- paper:arxiv-2610-20609 -->
- **SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.20609) · [Code](https://github.com/ASGuard-UCI/safedrive-vla)  
  Xie, Shaoyuan · Zhang, Zihan · Wang, Jingxuan · Qu, Jiashu · Liang, Xiaoqing · Kong, Lingdong · Lu, Junchi · Christensen, Henrik I. · Chen, Qi Alfred  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、大语言模型、自然语言指令。论文讨论了在Bench2Drive等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `VLA` · `End-to-End` · `Reasoning`
<!-- /paper:arxiv-2610-20609 -->

<!-- paper:arxiv-2611-20107 -->
- **SAFER: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.20107) · [Project](https://ys-qu.github.io/safer-website/)  
  Qu, Yansong · Huang, Zilin · Sheng, Zihao · Chen, Sikai · Labi, Samuel  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。论文讨论了在CARLA等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2611-20107 -->

<!-- paper:arxiv-2609-04364 -->
- **Scalable Edge-assisted Fusion and Path Prediction for Connected Autonomous Vehicles** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.04364)  
  Landle, Tyler · Isenberg, Jackson · Chatterjee, Abhijit · Daglis, Alexandros · Ramachandran, Umakishore  
  论文学习驾驶环境的状态及其演化规律。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2609-04364 -->

<!-- paper:arxiv-2605-07195 -->
- **See Tomorrow, Act Today: Foresight-Driven Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2605.07195)  
  Zhang, Bozhou · Song, Nan · Wang, Yuang · Deng, Jiankang · Zhu, Xiatian · Zhang, Li  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2605-07195 -->

<!-- paper:arxiv-2608-29772 -->
- **Self-Aware Active Learning Enables Continual Improvement in Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.29772)  
  Hu, Dong · Huang, Chao · Lee, Carman K. M. · Kanoulas, Dimitrios  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、模仿学习。论文讨论了在CARLA等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2608-29772 -->

<!-- paper:arxiv-2603-02697 -->
- **ShareVerse: Multi-Agent Consistent Video Generation for Shared World Modeling** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.02697)  
  Zhu, Jiayi · Zhang, Jianing · Yang, Yiying · Cheng, Wei · Yuan, Xiaoyun  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及多智能体交互、时空建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Multi-View` · `Simulation`
<!-- /paper:arxiv-2603-02697 -->

<!-- paper:arxiv-2611-24457 -->
- **ShoWorld: Shape-Faithful Multi-Hypothesis Occupancy World Model** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.24457)  
  Yan, Zhiqiang · Wang, Guangfa · Wu, Yuan · Yang, Jian · Lee, Gim Hee  
  论文建模道路环境的三维占据及其时序变化。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2611-24457 -->

<!-- paper:arxiv-2611-29125 -->
- **SilentWAM: Planning in the Masked State of a Diffusion World Model** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.29125)  
  Zhao, Ziyu · Sun, Casey · Wang, Zeyu · Ma, Shicong · Zhang, Emily T · Lu, Cheng  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。  
  `Planning` · `Decision Making` · `Diffusion`
<!-- /paper:arxiv-2611-29125 -->

<!-- paper:arxiv-2610-13781 -->
- **SimVTA: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.13781) · [Project](https://opendrivelab.com/)  
  Jing, Changhui · Tian, Haochen · Li, Hongchen · Li, Tianyu · Wang, Caojun · Zhang, Zihao · Liu, Yanhao · Xie, Chengen · Li, Bailin · Zhao, Hao · Yang, Zhenjie  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及高斯溅射、强化学习。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Simulation`
<!-- /paper:arxiv-2610-13781 -->

<!-- paper:arxiv-2608-07468 -->
- **SimWAM: A Simple World Action Model for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.07468) · [Code](https://github.com/H-EmbodVis/SimWAM)  
  Zhao, Zongchuang · Zhou, Xin · Xu, Tianyang · Sun, Zhengyang · Zhou, Kaixuan · Wu, Yu · Li, Honglin · Liang, Dingkang · Bai, Xiang  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及流匹配、强化学习。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `End-to-End`
<!-- /paper:arxiv-2608-07468 -->

<!-- paper:arxiv-2609-03602 -->
- **SV-WAM: An Efficient Surround-View World-Action Model for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.03602) · [Project](https://jinyangwang427.github.io/SV-WAM/)  
  Wang, Jinyang · Li, Shiwei · Wang, Junjian · Deng, Zhiqiang · Gao, Jianbin · Zhao, Yihang · Liu, Liu · Zhao, Yongjia · Chen, Jinlong · Xu, Huirui · Pan, Yifeng · Liu, Kangwei · Ren, Fan · Tao, Ji · Yang, Minghao  
  论文对道路场景的视觉演化进行生成或预测。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Planning` · `End-to-End` · `Multi-View`
<!-- /paper:arxiv-2609-03602 -->

<!-- paper:arxiv-2611-23813 -->
- **SWIFT: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.23813)  
  Wang, Jiazhe · Yang, Tianyi · Li, Ruihang · Lu, Fan · Zeng, Xianming · Xu, Jianyun · Liu, Xingliang · Yang, Lei  
  论文对道路场景的视觉演化进行生成或预测。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2611-23813 -->

<!-- paper:arxiv-2603-24506 -->
- **Toward Physically Consistent Driving Video World Models under Challenging Trajectories** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.24506) · [Project](https://wm-research.github.io/PhyGenesis/)  
  Zhou, Jiawei · Zhu, Zhenxin · Du, Lingyi · Lyu, Linye · Zhou, Lijun · Wu, Zhanqian · Luo, Hongcheng · Tian, Zhuotao · Wang, Bing · Chen, Guang · Ye, Hangjun · Sun, Haiyang · Li, Yu  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及反事实场景。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Multi-View`
<!-- /paper:arxiv-2603-24506 -->

<!-- paper:arxiv-2611-05072 -->
- **Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.05072)  
  Wang, Junzhe · Zhang, Jinqing · Liu, Qingjie  
  论文对交通参与者及其交互过程进行建模。论文讨论了在NAVSIM、Bench2Drive等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2611-05072 -->

<!-- paper:arxiv-2611-24192 -->
- **TrajWAM: Trajectory-Conditioned Future Learning for Vision-Language Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.24192)  
  Fang, Xuerui · Kezierbieke, Gulimila · Wangxing, Chen · Li, Hui  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `BEV`
<!-- /paper:arxiv-2611-24192 -->

<!-- paper:arxiv-2512-02982 -->
- **U4D: Uncertainty-Aware 4D World Modeling from LiDAR Sequences** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_U4D_Uncertainty-Aware_4D_World_Modeling_from_LiDAR_Sequences_CVPR_2026_paper.html) · [Code](https://github.com/worldbench/U4D)  
  Xu, Xiang · Liang, Alan · Liu, Youquan · Li, Linfeng · Kong, Lingdong · Liu, Ziwei · Liu, Qingshan  
  论文建模驾驶场景的三维传感观测，摘要涉及点云表示、时空建模。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2512-02982 -->

<!-- paper:arxiv-2606-01935 -->
- **Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.01935)  
  Yao, Ziyang · Zhu, Zeyu · Jiang, YunCheng · Guo, Zibin · Zhao, Huijing  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及离散标记化。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2606-01935 -->

<!-- paper:arxiv-2611-12932 -->
- **URL-Sim: Unified and Regulated LiDAR Simulation for High-Fidelity Reconstruction of Dynamic Driving Scenes** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.12932)  
  Qian, Kefei · Feng, Xipeng · Li, Jie · Cao, Long · Chen, Yuhan · Huang, Xiangfei · Li, Guofa  
  论文建模驾驶场景的三维传感观测，摘要涉及高斯溅射、神经辐射场。论文讨论了在KITTI等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model` · `Simulation`
<!-- /paper:arxiv-2611-12932 -->

<!-- paper:arxiv-2609-37098 -->
- **V2X-WAM: A Cooperative World Action Model for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.37098)  
  You, Junwei · Tang, Weizhe · Wang, Can · Zhao, Yan · Hua, Jun · Shi, Haotian · Zhang, Wei · Wang, Lin · Ran, Bin  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。  
  `Planning` · `Decision Making` · `End-to-End` · `Reasoning`
<!-- /paper:arxiv-2609-37098 -->

<!-- paper:arxiv-2603-25741 -->
- **Vega: Learning to Drive with Natural Language Instructions** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.25741) · [Code](https://github.com/zuosc19/Vega)  
  Zuo, Sicheng · Li, Yuxuan · Zheng, Wenzhao · Zhu, Zheng · Zhou, Jie · Lu, Jiwen  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模、自回归预测。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2603-25741 -->

<!-- paper:arxiv-2609-33264 -->
- **VehDyn: A Driving World Model Benchmark for Vehicle Dynamics** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.33264)  
  Wang, Tianyi · Du, Wangsheng · Chen, Jiazhou · Zeng, Tianyi · Li, Xiangyu · Byeon, Jiseop · Wang, Yujin · Xu, Yiming · Wang, Yangyang · Gao, Bingzhao · Chen, Sikai · Guo, Zhaomiao · Jiao, Junfeng · Claudel, Christian · Bayen, Alexandre  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及层级或多尺度建模。研究目标包括用统一任务与数据条件比较相关模型。  
  `Dataset` · `Benchmark` · `Physical AI`
<!-- /paper:arxiv-2609-33264 -->

<!-- paper:arxiv-2606-13460 -->
- **VISA: VLM-Guided Instance Semantic Auditing for 3D Occupancy World Models** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.13460)  
  Xian, Ruiqi · Xian, Yuehan · Liang, Jing · Qi, Xuewei · Manocha, Dinesh  
  论文建模道路环境的三维占据及其时序变化，摘要涉及视觉语言建模。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model` · `VLM`
<!-- /paper:arxiv-2606-13460 -->

<!-- paper:arxiv-2608-20974 -->
- **WA-JEPA: Rethinking the Video JEPA Paradigm for World-Action Modeling in Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.20974) · [Code](https://github.com/AFARI-Research/WA-JEPA)  
  Wang, Xinlin · Xiang, Yujiao · Zhou, Yuheng · Wang, Jingqi · Huang, Minqing · Huang, Jiajie · Wei, Dongxu · Zhou, Tingguang · Wang, Xiyang · Chen, Gong · Xu, Zhi · Tan, Feiyang · Zhou, Hangning · Yang, Mu  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及流匹配、潜空间表征、自监督或无监督学习。论文讨论了在NAVSIM、nuPlan等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2608-20974 -->

<!-- paper:arxiv-2609-30436 -->
- **WALT: Learning World-Model-Aligned Latent Trajectories for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.30436)  
  Jia, Mingkai · Guo, Jiaxin · Shu, Zhijian · Xu, Jiawei · Li, Mingxiao · Cheng, Jintao · Tan, Ping · Yin, Wei  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2609-30436 -->

<!-- paper:arxiv-2512-06112 -->
- **WAM-Flow: Parallel Coarse-to-Fine Motion Planning via Discrete Flow Matching for Autonomous Driving** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_WAM-Flow_Parallel_Coarse-to-Fine_Motion_Planning_via_Discrete_Flow_Matching_for_CVPR_2026_paper.html) · [Code](https://github.com/fudan-generative-vision/WAM-Flow)  
  Xu, Yifang · Cui, Jiahao · Cai, Feipeng · Zhu, Zhihao · Shang, Hanlin · Luan, Shan · Xu, Mingwang · Zhang, Neng · Li, Yaoyi · Cai, Jia · Zhu, Siyu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模、流匹配。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `VLA`
<!-- /paper:arxiv-2512-06112 -->

<!-- paper:arxiv-2611-07939 -->
- **WAM-Sim0.1: World Anchored Memory Meets Online RL for Consistent and Realistic Driving Simulation** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.07939) · [Project](https://fudan-generative-vision.github.io/WAM-Sim)  
  Cui, Jiahao · Li, Jiaye · Zhang, Wenhao · Li, Yaoyi · Luan, Shan · Tang, Quanhui · Han, Jianhua · Cheng, Lin · Xu, Hang · Zhu, Siyu  
  论文对交通参与者及其交互过程进行建模，摘要涉及视觉语言建模、层级或多尺度建模。论文讨论了在nuScenes等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `VLM`
<!-- /paper:arxiv-2611-07939 -->

<!-- paper:arxiv-2610-22825 -->
- **World Action Critic (WAC) Model: Joint Foresight and Criticism for Policy Learning** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.22825)  
  Zhang, Xiangteng · Liu, Haoyuan · Guan, Yang · Duan, Jingliang · Lyu, Yao · Zhang, Tao · Zhang, Shuai · Sheng, Kehua · Zhang, Bo · Li, Shengbo Eben  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及反事实场景。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2610-22825 -->

<!-- paper:arxiv-2607-10630 -->
- **World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.10630)  
  Nie, Tong · Mei, Yuewen · He, Junlin · Tang, Yihong · Sun, Jian · Ma, Wei  
  论文对交通参与者及其交互过程进行建模，摘要涉及自回归预测、反事实场景、多智能体交互。论文讨论了在nuPlan等数据或基准上的评测。  
  `Simulation` · `Multi-Agent` · `Planning` · `Long Tail`
<!-- /paper:arxiv-2607-10630 -->

<!-- paper:arxiv-2609-16697 -->
- **World Models for Embodied Intelligence: From Plausible to Controllable to Actionable** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.16697) · [Project](https://3dagentworld.github.io/EmbodiedWM/)  
  Yao, Nanjie · Wang, Hao · Cheng, Chong · Chen, Zhikang · Li, Wenzhe · Lyu, Jiafei · Shen, Li · Zhao, Peilin · Lu, Zongqing · Huang, Gao · Hoi, Steven · Tao, Dacheng · Ye, Deheng  
  文章从感知上可信、可干预到能支持行动三个层次梳理具身世界模型，分析长时一致性、因果干预、验证和恢复等因素如何影响闭环控制。  
  `Survey` · `Physical AI` · `Embodied Intelligence`
<!-- /paper:arxiv-2609-16697 -->

<!-- paper:arxiv-2609-36438 -->
- **World4Scorer: Outcome-Grounded World Modeling for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2609.36438)  
  Pei, Jieyuan · Lu, Meiyi · Ang, Sining · Zhao, Yubo · Hu, Zhangyi · Xu, Mingwei · Ding, Haokai · Li, Wei · You, Zihan · Zheng, Jianwei · Yu, Li · Pan, Yifeng · Tao, Ji · Zhang, Rongjunchen · Wang, Yan  
  论文学习驾驶环境的状态及其演化规律。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2609-36438 -->

<!-- paper:arxiv-2512-10958 -->
- **WorldLens: Full-Spectrum Evaluations of Driving World Models in Real World** · **CVPR 2026** · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_WorldLens_Full-Spectrum_Evaluations_of_Driving_World_Models_in_Real_World_CVPR_2026_paper.html) · [Code](https://github.com/worldbench/WorldLens) · [Project](https://worldbench.github.io/worldlens)  
  Liang, Ao · Kong, Lingdong · Yan, Tianyi · Liu, Hongsi · Yang, Wesley · Huang, Ziqi · Yin, Wei · Zuo, Jialong · Hu, Yixuan · Zhu, Dekai · Lu, Dongyue · Liu, Youquan · Jiang, Guangfeng · Li, Linfeng · Li, Xiangtai · Zhuo, Long · Ng, Lai Xing · Cottereau, Benoit R. · Gao, Changxin · Pan, Liang · Ooi, Wei Tsang · Liu, Ziwei  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2512-10958 -->

<!-- paper:arxiv-2611-36881 -->
- **WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2611.36881)  
  Feng, Cong · Wang, Jiakai · Wang, Haozheng · Feng, Pu · Bai, Xuesong · He, Hui · Liu, Xianglong  
  论文搭建或改进自动驾驶仿真流程。  
  `Simulation` · `Generative World Model` · `Planning` · `Occupancy`
<!-- /paper:arxiv-2611-36881 -->

<!-- paper:arxiv-2509-23402 -->
- **WorldSplat: Gaussian-Centric Feed-Forward 4D Scene Generation for Autonomous Driving** · **ICLR 2026** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6fa4a1def9d60b5bf6078e13c900c45c-Abstract-Conference.html) · [Code](https://github.com/xiaomi-research/worldsplat)  
  Zhu, Ziyue · Wu, Zhanqian · Zhu, Zhenxin · Zhou, Lijun · Sun, Haiyang · Wan, Bing · Ma, Kun · Chen, Guang · Ye, Hangjun · Xie, Jin · Yang, jian  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、高斯溅射。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Diffusion`
<!-- /paper:arxiv-2509-23402 -->

<!-- paper:arxiv-2603-14497 -->
- **WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.14497)  
  Englmeier, Stefan · Winter, Katharina · Flohr, Fabian B.  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言建模。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `VLM` · `Reasoning`
<!-- /paper:arxiv-2603-14497 -->

<!-- paper:arxiv-2606-28758 -->
- **X-Mind: Efficient Visual Chain-of-Thought via Predictive World Model for End-to-End Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.28758)  
  Zhao, Bohao · Wei, Chengrui · Jiang, Guangfeng · Liu, Ruixin · Lv, Xuejie · Liang, Liu · Deng, Sutao · Fan, Xiuyang · Zheng, Pengkun · Zhou, Jinyun · Guo, Rui · Liu, Hanpeng · Zheng, Yutong · Guo, Yi · Zheng, Xinlong · Luo, Qingyu · Ding, Zhuangzhuang · Zhang, Yu · Zhang, Hang · Liu, Xianming  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、交通规范、鸟瞰图表征。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `VLA` · `End-to-End` · `Diffusion` · `Reasoning` · `Traffic Rules`
<!-- /paper:arxiv-2606-28758 -->

<!-- paper:arxiv-2603-19979 -->
- **X-World: Controllable Ego-Centric Multi-Camera World Models for Scalable End-to-End Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.19979)  
  Zheng, Chaoda · Li, Sean · Deng, Jinhao · Wang, Zhennan · Chen, Shijia · Xiao, Liqiang · Chi, Ziheng · Lin, Hongbin · Chen, Kangjie · Wang, Boyang · Zhang, Yu · Liu, Xianming  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及自车动作或轨迹条件。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `End-to-End` · `Multi-View`
<!-- /paper:arxiv-2603-19979 -->

<!-- paper:arxiv-2605-18137 -->
- **Xiaomi Auto World Model: A Joint World Model Integrating Reconstruction and Generation for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2605.18137)  
  Zhou, Lijun · Luo, Hongcheng · Zhu, Zhenxin · Chi, Cheng · Tu, Mingfei · Xiong, Kaixin · Gong, Lei · Wu, Zhanqian · Zhang, Zehan · Li, Fangzhen · Li, Hao · Shen, Yingying · He, Jiale · Zhu, Haohui · Zhao, Shan · Wang, Kai · Zhan, Zhiwei · Pu, Yuechuan · Tan, Kaiyuan · Yang, Ruiling · Wang, Xianqi · Yan, Tianyi · Zhou, Jiawei · Zhang, Lei · Zhao, Jingyang · Zhou, Xi · Sun, Chitian · Wu, Chenming · Deng, Jiong · Xie, Hongwei · Lu, Ming · Ma, Kun · Chen, Long · Chen, Guang · Ye, Hangjun · Wang, Bing · Sun, Haiyang  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及跨视角一致性建模。研究目标包括用于驾驶场景复现、编辑或传感仿真。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2605-18137 -->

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

<!-- paper:arxiv-2507-09144 -->
- **$I^{2}$-World: Intra-Inter Tokenization for Efficient Dynamic 4D Scene Forecasting** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2507.09144) · [Code](https://github.com/lzzzzzm/II-World)  
  Liao, Zhimin · Wei, Ping · Zhang, Ruijie · Chen, Shuaijia · Wang, Haoxuan · Ren, Ziyang  
  论文学习驾驶环境的状态及其演化规律，摘要涉及时空占据表示。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Occupancy`
<!-- /paper:arxiv-2507-09144 -->

<!-- paper:arxiv-2509-20251 -->
- **4D Driving Scene Generation With Stereo Forcing** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2509.20251) · [Project](https://jiangxb98.github.io/PhiGensis/)  
  Lu, Hao · Ma, Zhuang · Jiang, Guangfeng · Ge, Wenhang · Li, Bohan · Cai, Yuzhan · Zheng, Wenzhao · Zhang, Yunpeng · Chen, Yingcong  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、高斯溅射。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2509-20251 -->

<!-- paper:arxiv-2510-16732 -->
- **A Comprehensive Survey on World Models for Embodied AI** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.16732)  
  Li, Xinqing · He, Xin · Zhang, Le · Wu, Min · Li, Xiaoli · Liu, Yun  
  本文综述面向自动驾驶的相关研究，涉及反事实场景。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `Simulation` · `Counterfactuals`
<!-- /paper:arxiv-2510-16732 -->

<!-- paper:arxiv-2501-11260 -->
- **A Survey of World Models for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2501.11260)  
  Feng, Tuo · Wang, Wenguan · Yang, Yi  
  本文综述面向自动驾驶的相关研究，涉及强化学习、潜空间表征、鸟瞰图表征。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `Planning` · `Diffusion` · `Occupancy` · `Reinforcement Learning` · `BEV`
<!-- /paper:arxiv-2501-11260 -->

<!-- paper:arxiv-2511-20325 -->
- **AD-R1: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving with Impartial World Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2511.20325)  
  Yan, Tianyi · Tang, Tao · Gui, Xingtai · Li, Yongkang · Zhesng, Jiasen · Huang, Weiyao · Kong, Lingdong · Han, Wencheng · Zhou, Xia · Zhang, Xueyang · Zhan, Yifei · Zhan, Kun · Xu, Cheng-zhong · Shen, Jianbing  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、反事实场景。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `End-to-End` · `Reinforcement Learning`
<!-- /paper:arxiv-2511-20325 -->

<!-- paper:arxiv-2501-13072 -->
- **AdaWM: Adaptive World Model based Planning for Autonomous Driving** · **ICLR 2025** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d4c745dcbaf8ef0d7e145754e31b1516-Abstract-Conference.html)  
  Wang, Hang · Ye, Xin · Tao, Feng · Pan, Chenbin · Mallik, Abhirup · Yaman, Burhaneddin · Ren, Liu · Zhang, Junshan  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、潜空间表征。论文讨论了在CARLA等数据或基准上的评测。  
  `Planning` · `Decision Making` · `Reinforcement Learning`
<!-- /paper:arxiv-2501-13072 -->

<!-- paper:arxiv-2510-16500 -->
- **Advancing Off-Road Autonomous Driving: The Large-Scale ORAD-3D Dataset and Comprehensive Benchmarks** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.16500) · [Code](https://github.com/chaytonmin/ORAD-3D-Dataset-For-Off-Road-AD)  
  Min, Chen · Mei, Jilin · Zhai, Heng · Wang, Shuai · Sun, Tong · Kong, Fanjie · Li, Haoyang · Mao, Fangyuan · Liu, Fuyang · Wang, Shuo · Nie, Yiming · Zhu, Qi · Xiao, Liang · Zhao, Dawei · Hu, Yu  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及视觉语言建模。研究目标包括用统一任务与数据条件比较相关模型。  
  `Dataset` · `Benchmark`
<!-- /paper:arxiv-2510-16500 -->

<!-- paper:arxiv-2503-07338 -->
- **Aligned Delta-Triplane Transformers as Occupancy World Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.07338) · [Code](https://github.com/kyoran/ADTT)  
  Xu, Haoran · Peng, Peixi · Guo, Shijun · Tan, Guang · Chang, Yiqian · Zhao, Yisen · Wang, Shuaixian · Tian, Yonghong  
  论文建模道路环境的三维占据及其时序变化，摘要涉及自车动作或轨迹条件、注意力或 Transformer。论文讨论了在Occ3D等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2503-07338 -->

<!-- paper:arxiv-2502-14801 -->
- **AVD2: Accident Video Diffusion for Accident Video Description** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2502.14801) · [Project](https://an-answer-tree.github.io/)  
  Li, Cheng · Zhou, Keyuan · Liu, Tong · Wang, Yu · Zhuang, Mingqiao · Gao, Huan-ang · Jin, Bu · Zhao, Hao  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、自然语言指令。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Diffusion` · `Reasoning`
<!-- /paper:arxiv-2502-14801 -->

<!-- paper:arxiv-2503-22231 -->
- **CoGen: 3D Consistent Video Generation via Adaptive Conditioning for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.22231)  
  Ji, Yishen · Zhu, Ziyue · Zhu, Zhenxin · Xiong, Kaixin · Lu, Ming · Li, Zhiqi · Zhou, Lijun · Sun, Haiyang · Wang, Bing · Lu, Tong  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及道路地图或三维布局。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2503-22231 -->

<!-- paper:arxiv-2506-09042 -->
- **Cosmos-Drive-Dreams: Scalable Synthetic Driving Data Generation with World Foundation Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2506.09042) · [Project](https://research.nvidia.com/labs/toronto-ai/cosmos_drive_dreams/)  
  Ren, Xuanchi · Lu, Yifan · Cao, Tianshi · Gao, Ruiyuan · Huang, Shengyu · Sabour, Amirmojtaba · Shen, Tianchang · Pfaff, Tobias · Wu, Jay Zhangjie · Chen, Runjian · Kim, Seung Wook · Gao, Jun · Leal-Taixe, Laura · Chen, Mike · Fidler, Sanja · Ling, Huan  
  Cosmos-Drive-Dreams 用世界基础模型批量生成多样的驾驶视频，补充真实数据中较难采集的场景，并探索合成数据对驾驶感知和策略训练的作用。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2506-09042 -->

<!-- paper:arxiv-2510-07944 -->
- **CVD-STORM: Cross-View Video Diffusion with Spatial-Temporal Reconstruction Model for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.07944) · [Project](https://sensetime-fvg.github.io/CVD-STORM)  
  Zhang, Tianrui · Liu, Yichen · Guo, Zilin · Guo, Yuxin · Ni, Jingcheng · Ding, Chenjing · Xu, Dan · Lu, Lewei · Wu, Zehuan  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、跨视角一致性建模、时空建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Diffusion` · `Multi-View`
<!-- /paper:arxiv-2510-07944 -->

<!-- paper:arxiv-2503-15208 -->
- **DiST-4D: Disentangled Spatiotemporal Diffusion with Metric Depth for 4D Driving Scene Generation** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.15208) · [Project](https://royalmelon0505.github.io/DiST-4D/)  
  Guo, Jiazhe · Ding, Yikang · Chen, Xiwu · Chen, Shuo · Li, Bohan · Zou, Yingshuang · Lyu, Xiaoyang · Tan, Feiyang · Qi, Xiaojuan · Li, Zhiheng · Zhao, Hao  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及扩散模型。研究目标包括用于驾驶场景复现、编辑或传感仿真。  
  `4D Reconstruction` · `Simulation` · `Diffusion`
<!-- /paper:arxiv-2503-15208 -->

<!-- paper:arxiv-2504-19614 -->
- **DiVE: Efficient Multi-View Driving Scenes Generation Based on Video Diffusion Transformer** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2504.19614)  
  Jiang, Junpeng · Hong, Gangyi · Zhang, Miao · Hu, Hengtong · Zhan, Kun · Shao, Rui · Nie, Liqiang  
  DiVE 使用鸟瞰布局与文字条件驱动多视角视频扩散。多控制分支蒸馏和逐步提升分辨率的采样方法用于减少生成开销。  
  `Video Generation` · `Generative World Model` · `Diffusion` · `Multi-View` · `BEV`
<!-- /paper:arxiv-2504-19614 -->

<!-- paper:arxiv-2501-16733 -->
- **Dream to Drive with Predictive Individual World Model** · **IEEE T-IV 2025** · [Paper](https://arxiv.org/abs/2501.16733) · [Code](https://github.com/gaoyinfeng/PIWM)  
  Gao, Yinfeng · Zhang, Qichao · Ding, Da-wei · Zhao, Dongbin  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2501-16733 -->

<!-- paper:arxiv-2510-06209 -->
- **Drive&amp;Gen: Co-Evaluating End-to-End Driving and Video Generation Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.06209)  
  Wang, Jiahao · Yang, Zhenpei · Bai, Yijing · Li, Yingwei · Zou, Yuliang · Sun, Bo · Kundu, Abhijit · Lezama, Jose · Huang, Luna Yue · Zhu, Zehao · Hwang, Jyh-Jing · Anguelov, Dragomir · Tan, Mingxing · Jiang, Chiyu Max  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model` · `End-to-End`
<!-- /paper:arxiv-2510-06209 -->

<!-- paper:arxiv-2408-00415 -->
- **DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_DriveArena_A_Closed-loop_Generative_Simulation_Platform_for_Autonomous_Driving_ICCV_2025_paper.html)  
  Yang, Xuemeng · Wen, Licheng · Ma, Yukai · Mei, Jianbiao · Li, Xin · Wei, Tiantian · Lei, Wenjie · Fu, Daocheng · Cai, Pinlong · Dou, Min · Shi, Botian · He, Liang · Liu, Yong · Qiao, Yu  
  DriveArena 由控制交通参与者的仿真器和生成相机观测的世界模型组成。驾驶策略的动作会反馈到环境，实现对端到端驾驶的闭环测试。  
  `Simulation` · `Generative World Model` · `Driving Agent`
<!-- /paper:arxiv-2408-00415 -->

<!-- paper:arxiv-2504-18576 -->
- **DriVerse: Navigation World Model for Driving Simulation via Multimodal Trajectory Prompting and Motion Alignment** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2504.18576) · [Code](https://github.com/shalfun/DriVerse)  
  Li, Xiaofan · Wu, Chenming · Yang, Zhao · Xu, Zhihao · Liang, Dingkang · Zhang, Yumeng · Wan, Ji · Wang, Jun  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。  
  `Planning` · `Decision Making` · `Simulation`
<!-- /paper:arxiv-2504-18576 -->

<!-- paper:arxiv-2412-18607 -->
- **DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_DrivingGPT_Unifying_Driving_World_Modeling_and_Planning_with_Multi-modal_Autoregressive_ICCV_2025_paper.html) · [Project](https://rogerchern.github.io/DrivingGPT/)  
  Chen, Yuntao · Wang, Yuqi · Zhang, Zhaoxiang  
  DrivingGPT 用一个多模态自回归 Transformer 同时建模驾驶视觉序列和动作，将未来场景预测与轨迹规划放在同一生成框架中。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2412-18607 -->

<!-- paper:arxiv-2507-23325 -->
- **DualTopo: Spatio-Temporal Lane Graph Generation with Dual Latent World Models and Parallel Query Supervision** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2507.23325)  
  Yang, Yiming · Lin, Hongbin · Luo, Yueru · Fu, Suzhong · Zheng, Chao · Yan, Xinrui · Tang, Kun · Lv, Chen · Cui, Shuguang · Li, Zhen  
  论文学习驾驶环境的状态及其演化规律，摘要涉及时空建模。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2507-23325 -->

<!-- paper:arxiv-2410-18084 -->
- **DynamicCity: Large-Scale 4D Occupancy Generation from Dynamic Scenes** · **ICLR 2025** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6506964d22ede4d36adae956e6a9919a-Abstract-Conference.html) · [Code](https://github.com/3DTopia/DynamicCity) · [Project](https://dynamic-city.github.io/)  
  Bian, Hengwei · Kong, Lingdong · Xie, Haozhe · Pan, Liang · Qiao, Yu · Liu, Ziwei  
  论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2410-18084 -->

<!-- paper:arxiv-2504-01941 -->
- **End-to-End Driving with Online Trajectory Evaluation via BEV World Model** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Li_End-to-End_Driving_with_Online_Trajectory_Evaluation_via_BEV_World_Model_ICCV_2025_paper.html) · [Code](https://github.com/liyingyanUCAS/WoTE)  
  Li, Yingyan · Wang, Yuqi · Liu, Yang · He, Jiawei · Fan, Lue · Zhang, Zhaoxiang  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。论文讨论了在CARLA、NAVSIM、Bench2Drive等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End` · `Simulation` · `BEV`
<!-- /paper:arxiv-2504-01941 -->

<!-- paper:arxiv-2406-08481 -->
- **Enhancing End-to-End Autonomous Driving with Latent World Model** · **ICLR 2025** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6aa4967920e495e90aeeaa3acf18d019-Abstract-Conference.html) · [Code](https://github.com/BraveGroup/LAW)  
  Li, Yingyan · Fan, Lue · He, Jiawei · Wang, Yuqi · Chen, Yuntao · Zhang, Zhaoxiang · Tan, Tieniu  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。论文讨论了在nuScenes、CARLA、NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End`
<!-- /paper:arxiv-2406-08481 -->

<!-- paper:arxiv-2506-24113 -->
- **Epona: Autoregressive Diffusion World Model for Autonomous Driving** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Epona_Autoregressive_Diffusion_World_Model_for_Autonomous_Driving_ICCV_2025_paper.html) · [Code](https://github.com/Kevin-thu/Epona) · [Project](https://kevin-thu.github.io/Epona/)  
  Zhang, Kaiwen · Tang, Zhenyu · Hu, Xiaotao · Pan, Xingang · Guo, Xiaoyang · Liu, Yuan · Huang, Jingwei · Yuan, Li · Zhang, Qian · Long, Xiao-Xiao · Cao, Xun · Yin, Wei  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Planning` · `End-to-End` · `Diffusion`
<!-- /paper:arxiv-2506-24113 -->

<!-- paper:arxiv-2506-20134 -->
- **From 2D to 3D Cognition: A Brief Survey of General World Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2506.20134)  
  Xie, Ningwei · Tian, Zizi · Yang, Lei · Zhang, Xiao-Ping · Guo, Meng · Li, Jie  
  本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `Simulation` · `Reasoning`
<!-- /paper:arxiv-2506-20134 -->

<!-- paper:arxiv-2510-19654 -->
- **From Forecasting to Planning: Policy World Model for Collaborative State-Action Prediction** · **NeurIPS 2025** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c3b3c5f9297ad0012cfe7188c34cea0e-Abstract-Conference.html) · [Code](https://github.com/6550Zhao/Policy-World-Model)  
  Zhao, Zhida · Fu, Talas · Wang, Yifan · Wang, Lijun · Lu, Huchuan  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。  
  `Planning` · `Decision Making` · `Multi-View`
<!-- /paper:arxiv-2510-19654 -->

<!-- paper:arxiv-2505-17685 -->
- **FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving** · **NeurIPS 2025** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61466f2c7a87edfa5898665c70af0e90-Abstract-Conference.html)  
  Zeng, Shuang · Chang, Xinyuan · Xie, Mengwei · Liu, Xinran · Bai, Yifan · Pan, Zheng · Xu, Mu · Wei, Xing · Guo, Ning  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及时空建模。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `VLA`
<!-- /paper:arxiv-2505-17685 -->

<!-- paper:arxiv-2412-10373 -->
- **GaussianWorld: Gaussian World Model for Streaming 3D Occupancy Prediction** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zuo_GaussianWorld_Gaussian_World_Model_for_Streaming_3D_Occupancy_Prediction_CVPR_2025_paper.html) · [Code](https://github.com/zuosc19/GaussianWorld)  
  Zuo, Sicheng · Zheng, Wenzhao · Huang, Yuanhui · Zhou, Jie · Lu, Jiwen  
  论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示、自车动作或轨迹条件。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2412-10373 -->

<!-- paper:arxiv-2412-11198 -->
- **GEM: A Generalizable Ego-Vision Multimodal World Model for Fine-Grained Ego-Motion, Object Dynamics, and Scene Composition Control** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Hassan_GEM_A_Generalizable_Ego-Vision_Multimodal_World_Model_for_Fine-Grained_Ego-Motion_CVPR_2025_paper.html) · [Project](https://vita-epfl.github.io/GEM.github.io/)  
  Hassan, Mariam · Stapf, Sebastian · Rahimi, Ahmad · Rezende, Pedro M B · Haghighi, Yasaman · Brüggemann, David · Katircioglu, Isinsu · Zhang, Lin · Chen, Xiaoran · Saha, Suman · Cannici, Marco · Aljalbout, Elie · Ye, Botao · Wang, Xi · Davtyan, Aram · Salzmann, Mathieu · Scaramuzza, Davide · Pollefeys, Marc · Favaro, Paolo · Alahi, Alexandre  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自回归预测。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2412-11198 -->

<!-- paper:arxiv-2503-14945 -->
- **Generating Multimodal Driving Scenes via Next-Scene Prediction** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Generating_Multimodal_Driving_Scenes_via_Next-Scene_Prediction_CVPR_2025_paper.html) · [Project](https://yanhaowu.github.io/UMGen/)  
  Wu, Yanhao · Zhang, Haoyang · Lin, Tianwei · Huang, Lichao · Luo, Shujie · Wu, Rui · Qiu, Congpei · Ke, Wei · Zhang, Tong  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2503-14945 -->

<!-- paper:arxiv-2505-22421 -->
- **GeoDrive: 3D Geometry-Informed Driving World Model with Precise Action Control** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2505.22421)  
  Chen, Anthony · Zheng, Wenzhao · Wang, Yida · Zhang, Xueyang · Zhan, Kun · Jia, Peng · Keutzer, Kurt · Zhang, Shanghang  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2505-22421 -->

<!-- paper:arxiv-2501-14729 -->
- **HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_HERMES_A_Unified_Self-Driving_World_Model_for_Simultaneous_3D_Scene_ICCV_2025_paper.html) · [Code](https://github.com/LMD0311/HERMES) · [Project](https://lmd0311.github.io/HERMES/)  
  Zhou, Xin · Liang, Dingkang · Tu, Sifan · Chen, Xiwu · Ding, Yikang · Zhang, Dingyuan · Tan, Feiyang · Zhao, Hengshuang · Bai, Xiang  
  论文学习驾驶环境的状态及其演化规律，摘要涉及大语言模型、鸟瞰图表征。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2501-14729 -->

<!-- paper:arxiv-2508-11428 -->
- **ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2508.11428)  
  Li, Jingyu · Zhang, Bozhou · Jin, Xin · Deng, Jiankang · Zhu, Xiatian · Zhang, Li  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `VLM` · `End-to-End` · `Driving Agent`
<!-- /paper:arxiv-2508-11428 -->

<!-- paper:arxiv-2512-18850 -->
- **InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.18850)  
  Khanzada, Feeza Khan · Kwon, Jaerock  
  论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习。论文讨论了在CARLA等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2512-18850 -->

<!-- paper:arxiv-2509-11959 -->
- **Learning to Generate 4D LiDAR Sequences** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2509.11959)  
  Liang, Ao · Liu, Youquan · Yang, Yu · Lu, Dongyue · Li, Linfeng · Kong, Lingdong · Zhao, Huaici · Ooi, Wei Tsang  
  论文建模驾驶场景的三维传感观测，摘要涉及点云表示。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2509-11959 -->

<!-- paper:arxiv-2508-03692 -->
- **LiDARCrafter: Dynamic 4D World Modeling from LiDAR Sequences** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2508.03692) · [Project](https://lidarcrafter.github.io/)  
  Liang, Ao · Liu, Youquan · Yang, Yu · Lu, Dongyue · Li, Linfeng · Kong, Lingdong · Zhao, Huaici · Ooi, Wei Tsang  
  论文建模驾驶场景的三维传感观测，摘要涉及自回归预测、点云表示、时空占据表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2508-03692 -->

<!-- paper:arxiv-2506-01546 -->
- **LongDWM: Cross-Granularity Distillation for Building a Long-Term Driving World Model** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2506.01546) · [Project](https://Wang-Xiaodong1899.github.io/longdwm/)  
  Wang, Xiaodong · Wu, Zhirong · Peng, Peixi  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。论文讨论了在nuScenes等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2506-01546 -->

<!-- paper:arxiv-2508-19204 -->
- **LSD-3D: Large-Scale 3D Driving Scene Generation with Geometry Grounding** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2508.19204) · [Project](https://princeton-computational-imaging.github.io/LSD-3D/)  
  Ost, Julian · Ramazzina, Andrea · Joshi, Amogh · Bömer, Maximilian · Bijelic, Mario · Heide, Felix  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2508-19204 -->

<!-- paper:arxiv-2411-13807 -->
- **MagicDrive-V2: High-Resolution Long Video Generation for Autonomous Driving with Adaptive Control** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Gao_MagicDrive-V2_High-Resolution_Long_Video_Generation_for_Autonomous_Driving_with_Adaptive_ICCV_2025_paper.html) · [Project](https://gaoruiyuan.com/magicdrive-v2/)  
  Gao, Ruiyuan · Chen, Kai · Xiao, Bo · Hong, Lanqing · Li, Zhenguo · Xu, Qiang  
  MagicDrive-V2 采用多视角扩散 Transformer 和时空条件编码生成长视频，可用三维布局与文字控制几何和场景内容。  
  `Video Generation` · `Generative World Model` · `Multi-View`
<!-- /paper:arxiv-2411-13807 -->

<!-- paper:arxiv-2502-11663 -->
- **MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_MaskGWM_A_Generalizable_Driving_World_Model_with_Video_Mask_Reconstruction_CVPR_2025_paper.html) · [Code](https://github.com/SenseTime-FVG/OpenDWM)  
  Ni, Jingcheng · Guo, Yuxin · Liu, Yichen · Chen, Rui · Lu, Lewei · Wu, Zehuan  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、扩散模型、跨视角一致性建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Multi-View`
<!-- /paper:arxiv-2502-11663 -->

<!-- paper:arxiv-2503-15875 -->
- **MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.15875)  
  Wang, Haiguang · Liu, Daqi · Xie, Hongwei · Liu, Haisong · Ma, Enhui · Yu, Kaicheng · Wang, Limin · Wang, Bing  
  论文对道路场景的视觉演化进行生成或预测。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Multi-View`
<!-- /paper:arxiv-2503-15875 -->

<!-- paper:arxiv-2512-04441 -->
- **MindDrive: An All-in-One Framework Bridging World Models and Vision-Language Model for End-to-End Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.04441)  
  Sun, Bin · Cao, Yaoguang · Wang, Yan · Wang, Rui · Shang, Jiachen · Feng, Xiejie · Lu, Jiayi · Shi, Jia · Yang, Shichun · Yan, Xiaoyu · Song, Ziying  
  论文搭建或改进自动驾驶仿真流程，摘要涉及视觉语言建模、反事实场景。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Simulation` · `Generative World Model` · `VLM` · `End-to-End` · `Reasoning` · `Explainability`
<!-- /paper:arxiv-2512-04441 -->

<!-- paper:arxiv-2508-14327 -->
- **MoVieDrive: Urban Scene Synthesis with Multi-Modal Multi-View Video Diffusion Transformer** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2508.14327)  
  Wu, Guile · Huang, David · Bai, Dongfeng · Liu, Bingbing  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、注意力或 Transformer。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Diffusion` · `Multi-View`
<!-- /paper:arxiv-2508-14327 -->

<!-- paper:arxiv-2311-11762 -->
- **MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations** · **IEEE IV 2025** · [Paper](https://arxiv.org/abs/2311.11762)  
  Bogdoll, Daniel · Yang, Yitian · Joseph, Tim · Yazgan, Melih · Zöllner, J. Marius  
  论文学习驾驶环境的状态及其演化规律。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2311-11762 -->

<!-- paper:arxiv-2409-18341 -->
- **Navigation-Guided Sparse Scene Representation for End-to-End Autonomous Driving** · **ICLR 2025** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/47cf6de08432fb54ffd6b44fc1260413-Abstract-Conference.html) · [Code](https://github.com/PeidongLi/SSR)  
  Li, Peidong · Cui, Dixiao  
  论文学习驾驶环境的状态及其演化规律。论文讨论了在CARLA等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End`
<!-- /paper:arxiv-2409-18341 -->

<!-- paper:arxiv-2502-15180 -->
- **OccProphet: Pushing Efficiency Frontier of Camera-Only 4D Occupancy Forecasting with Observer-Forecaster-Refiner Framework** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2502.15180) · [Code](https://github.com/JLChen-C/OccProphet)  
  Chen, Junliang · Xu, Huaiyuan · Wang, Yi · Chau, Lap-Pui  
  论文建模道路环境的三维占据及其时序变化，摘要涉及时空建模。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2502-15180 -->

<!-- paper:arxiv-2512-14225 -->
- **OmniGen: Unified Multimodal Sensor Generation for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.14225)  
  Tang, Tao · Ma, Enhui · zhou, xia · Wang, Letian · Yan, Tianyi · Zhang, Xueyang · Zhan, Kun · Jia, Peng · Lang, XianPeng · Bian, Jia-Wang · Yu, Kaicheng · Liang, Xiaodan  
  论文建模驾驶场景的三维传感观测，摘要涉及鸟瞰图表征。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model` · `Multi-View` · `BEV`
<!-- /paper:arxiv-2512-14225 -->

<!-- paper:arxiv-2510-18313 -->
- **OmniNWM: Omniscient Driving Navigation World Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.18313) · [Project](https://arlo0o.github.io/OmniNWM/)  
  Li, Bohan · Ma, Zhuang · Du, Dalong · Peng, Baorui · Liang, Zhujin · Liu, Zhenqiang · Guo, Xianda · Zhu, Zheng · Ma, Chao · Jin, Yueming · Jin, Xin · Zhao, Hao · Zeng, Wenjun  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及自回归预测。论文讨论了在nuPlan等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2510-18313 -->

<!-- paper:arxiv-2511-21925 -->
- **OpenTwinMap: An Open-Source Digital Twin Generator for Urban Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2511.21925)  
  Richardson, Alex · Sprinkle, Jonathan  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及点云表示。研究目标包括用于驾驶场景复现、编辑或传感仿真。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2511-21925 -->

<!-- paper:arxiv-2507-13162 -->
- **Orbis: Overcoming Challenges of Long-Horizon Prediction in Driving World Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2507.13162) · [Project](https://lmb-freiburg.github.io/orbis.github.io/)  
  Mousakhan, Arian · Mittal, Sudhanshu · Galesso, Silvio · Farid, Karim · Brox, Thomas  
  Orbis 研究长时驾驶视频预测。作者通过简化模型设计，在单摄像头视频上学习场景演化，并评估了长时预测中的一致性和细节保真。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2507-13162 -->

<!-- paper:arxiv-2503-09215 -->
- **Other Vehicle Trajectories Are Also Needed: A Driving World Model Unifies Ego-Other Vehicle Trajectories in Video Latent Space** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.09215)  
  Zhu, Jian · Jia, Zhengyu · Gao, Tian · Deng, Jiaxin · Li, Shidi · Zhang, Lang · Liu, Fu · Jia, Peng · Lang, Xianpeng  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散 Transformer、鸟瞰图表征、时空建模。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `Simulation`
<!-- /paper:arxiv-2503-09215 -->

<!-- paper:arxiv-2505-18650 -->
- **ProphetDWM: A Driving World Model for Rolling Out Future Actions and Videos** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2505.18650)  
  Wang, Xiaodong · Peng, Peixi  
  论文对道路场景的视觉演化进行生成或预测。论文讨论了在nuScenes等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `End-to-End`
<!-- /paper:arxiv-2505-18650 -->

<!-- paper:arxiv-2505-16394 -->
- **Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)** · **NeurIPS 2025** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c2915bc5961edb04e209a524ec167522-Abstract-Conference.html)  
  Yang, Zhenjie · Jia, Xiaosong · Li, Qifeng · Yang, Xue · Yao, Maoqing · Yan, Junchi  
  论文对交通参与者及其交互过程进行建模，摘要涉及强化学习、模仿学习。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent` · `End-to-End` · `Reinforcement Learning`
<!-- /paper:arxiv-2505-16394 -->

<!-- paper:arxiv-2508-20471 -->
- **Realistic and Controllable 3D Gaussian-Guided Object Editing for Driving Video Generation** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2508.20471)  
  Li, Jiusi · Jiang, Jackson · Miao, Jinyu · Long, Miao · Wen, Tuopu · Jia, Peijin · Liu, Shengxiang · Yu, Chunlei · Liu, Maolin · Cai, Yuzhan · Jiang, Kun · Yang, Mengmeng · Yang, Diange  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及高斯溅射、层级或多尺度建模。论文讨论了在Waymo Open等数据或基准上的评测。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2508-20471 -->

<!-- paper:arxiv-2411-19548 -->
- **ReconDreamer: Crafting World Models for Driving Scene Reconstruction via Online Restoration** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_ReconDreamer_Crafting_World_Models_for_Driving_Scene_Reconstruction_via_Online_CVPR_2025_paper.html) · [Code](https://github.com/GigaAI-research/ReconDreamer) · [Project](https://recondreamer.github.io)  
  Ni, Chaojun · Zhao, Guosheng · Wang, Xiaofeng · Zhu, Zheng · Qin, Wenkang · Huang, Guan · Liu, Chen · Chen, Yuyin · Wang, Yida · Zhang, Xueyang · Zhan, Yifei · Zhan, Kun · Jia, Peng · Lang, Xianpeng · Wang, Xingang · Mei, Wenjun  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及高斯溅射、神经辐射场。研究目标包括用于驾驶场景复现、编辑或传感仿真。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2411-19548 -->

<!-- paper:arxiv-2506-09981 -->
- **ReSim: Reliable World Simulation for Autonomous Driving** · **NeurIPS 2025** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f502981cbe221d857ad409450a7917c3-Abstract-Conference.html) · [Project](https://opendrivelab.com/ReSim)  
  Yang, Jiazhi · Chitta, Kashyap · Gao, Shenyuan · Chen, Long · Shao, Yuqian · Jia, Xiaosong · Li, Hongyang · Geiger, Andreas · Yue, Xiangyu · Chen, Li  
  ReSim 混合真人驾驶日志与仿真中的非专家动作来训练可控世界模型，再用 Video2Reward 从预测视频估计奖励，辅助评估候选驾驶动作。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2506-09981 -->

<!-- paper:arxiv-2510-22973 -->
- **Scaling Up Occupancy-centric Driving Scene Generation: Dataset and Method** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.22973)  
  Li, Bohan · Jin, Xin · Zhu, Hu · Liu, Hongsi · Li, Ruikai · Guo, Jiazhe · Cai, Kaiwen · Ma, Chao · Jin, Yueming · Zhao, Hao · Yang, Xiaokang · Zeng, Wenjun  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及点云表示、时空建模。论文讨论了在nuPlan等数据或基准上的评测。  
  `Dataset` · `Benchmark` · `Occupancy` · `Multi-View` · `LiDAR`
<!-- /paper:arxiv-2510-22973 -->

<!-- paper:arxiv-2508-16512 -->
- **Seeing Clearly, Forgetting Deeply: Revisiting Fine-Tuned Video Generators for Driving Simulation** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2508.16512)  
  Chang, Chun-Peng · Wang, Chen-Yu · Schmidt, Julian · Caesar, Holger · Pagani, Alain  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model` · `Simulation`
<!-- /paper:arxiv-2508-16512 -->

<!-- paper:arxiv-2502-07309 -->
- **Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving** · **ICLR 2025** · [Paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9c979c7a7bcc6a791c3b492697f97e1e-Abstract-Conference.html) · [Code](https://github.com/getterupper/PreWorld)  
  Li, Xiang · Li, Pengfei · Zheng, Yupeng · Sun, Wei · Wang, Yan · Chen, Yilun  
  论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示、自监督或无监督学习。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model` · `Planning`
<!-- /paper:arxiv-2502-07309 -->

<!-- paper:arxiv-2511-08585 -->
- **Simulating the Visual World with Artificial Intelligence: A Roadmap** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2511.08585) · [Project](https://world-model-roadmap.github.io/)  
  Yue, Jingtong · Huang, Ziqi · Chen, Zhaoxi · Wang, Xintao · Wan, Pengfei · Liu, Ziwei  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model` · `Planning` · `Simulation` · `Reasoning`
<!-- /paper:arxiv-2511-08585 -->

<!-- paper:arxiv-2503-13952 -->
- **SimWorld: A Unified Benchmark for Simulator-Conditioned Scene Generation via World Model** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.13952) · [Code](https://github.com/Li-Zn-H/SimWorld)  
  Li, Xinqing · Song, Ruiqi · Xie, Qingyu · Wu, Ye · Zeng, Nanxin · Ai, Yunfeng  
  论文构建面向驾驶研究的数据集或评测基准。  
  `Dataset` · `Benchmark` · `Simulation`
<!-- /paper:arxiv-2503-13952 -->

<!-- paper:arxiv-2511-22039 -->
- **SparseWorld-TC: Trajectory-Conditioned Sparse Occupancy World Model** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2511.22039)  
  Du, Jiayuan · Zhao, Yiming · Guo, Zhenglong · Pan, Yong · Hou, Wenbo · Hao, Zhihui · Zhan, Kun · Chen, Qijun  
  论文建模道路环境的三维占据及其时序变化，摘要涉及离散标记化、鸟瞰图表征。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model` · `End-to-End` · `BEV`
<!-- /paper:arxiv-2511-22039 -->

<!-- paper:arxiv-2510-17482 -->
- **SparseWorld: A Flexible, Adaptive, and Efficient 4D Occupancy World Model Powered by Sparse and Dynamic Queries** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.17482) · [Code](https://github.com/MSunDYY/SparseWorld)  
  Dang, Chenxu · Liu, Haiyan · Bao, Jason · An, Pei · Tang, Xinyue · PanAn · Ma, Jie · Sun, Bingchuan · Wang, Yan  
  论文建模道路环境的三维占据及其时序变化，摘要涉及时空占据表示。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model`
<!-- /paper:arxiv-2510-17482 -->

<!-- paper:arxiv-2506-13138 -->
- **STAGE: A Stream-Centric Generative World Model for Long-Horizon Driving-Scene Simulation** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2506.13138) · [Project](https://4dvlab.github.io/STAGE/)  
  Wang, Jiamin · Yao, Yichen · Feng, Xiang · Wu, Hang · Wang, Yaming · Huang, Qingqiu · Ma, Yuexin · Zhu, Xinge  
  论文搭建或改进自动驾驶仿真流程，摘要涉及层级或多尺度建模。论文讨论了在nuScenes等数据或基准上的评测。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2506-13138 -->

<!-- paper:arxiv-2509-13164 -->
- **TeraSim-World: Worldwide Safety-Critical Data Synthesis for End-to-End Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2509.13164)  
  Wang, Jiawei · Sun, Haowei · Yan, Xintao · Feng, Shuo · Gao, Jun · Liu, Henry X.  
  论文对道路场景的视觉演化进行生成或预测。  
  `Video Generation` · `Generative World Model` · `End-to-End`
<!-- /paper:arxiv-2509-13164 -->

<!-- paper:arxiv-2510-05865 -->
- **The Safety Challenge of World Models for Embodied AI Agents: A Review** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.05865)  
  Baraldi, Lorenzo · Zeng, Zifan · Zhang, Chongzhe · Nayak, Aradhana · Zhu, Hongbo · Liu, Feng · Zhang, Qunli · Wang, Peng · Liu, Shiming · Hu, Zheng · Cangelosi, Angelo · Baraldi, Lorenzo  
  综述自动驾驶与机器人领域世界模型的安全问题，聚焦场景和控制生成，并通过样本分析归纳模型预测中的常见失效模式。  
  `Survey` · `Simulation` · `Planning`
<!-- /paper:arxiv-2510-05865 -->

<!-- paper:arxiv-2512-03454 -->
- **Think Before You Drive: World Model-Inspired Multimodal Grounding for Autonomous Vehicles** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.03454)  
  Liao, Haicheng · Shen, Huanming · Wang, Bonan · Li, Yongkang · Tang, Yihong · Wang, Chengyue · Zhuang, Dingyi · Chen, Kehua · Yang, Hai · Xu, Chengzhong · Li, Zhenning  
  论文学习驾驶环境的状态及其演化规律，摘要涉及检索增强、分步推理、大语言模型。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `LLM` · `Dataset`
<!-- /paper:arxiv-2512-03454 -->

<!-- paper:arxiv-2503-13587 -->
- **UniFuture: A 4D Driving World Model for Future Generation and Perception** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2503.13587) · [Code](https://github.com/dk-liang/UniFuture) · [Project](https://dk-liang.github.io/UniFuture/)  
  Liang, Dingkang · Zhang, Dingyuan · Zhou, Xin · Tu, Sifan · Feng, Tianrui · Li, Xiaofan · Zhang, Yumeng · Du, Mingyang · Tan, Xiao · Bai, Xiang  
  论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征、时空建模、层级或多尺度建模。论文讨论了在nuScenes等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2503-13587 -->

<!-- paper:arxiv-2412-04842 -->
- **UniMLVG: Unified Framework for Multi-view Long Video Generation with Comprehensive Control Capabilities for Autonomous Driving** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_UniMLVG_Unified_Framework_for_Multi-view_Long_Video_Generation_with_Comprehensive_ICCV_2025_paper.html) · [Code](https://github.com/SenseTime-FVG/OpenDWM) · [Project](https://sensetime-fvg.github.io/UniMLVG/)  
  Chen, Rui · Wu, Zehuan · Liu, Yichen · Guo, Yuxin · Ni, Jingcheng · Xia, Haifeng · Xia, Siyu  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型、跨视角一致性建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Diffusion` · `Multi-View`
<!-- /paper:arxiv-2412-04842 -->

<!-- paper:arxiv-2503-24381 -->
- **UniOcc: A Unified Benchmark for Occupancy Forecasting and Prediction in Autonomous Driving** · **ICCV 2025** · [Paper](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_UniOcc_A_Unified_Benchmark_for_Occupancy_Forecasting_and_Prediction_in_ICCV_2025_paper.html) · [Project](https://uniocc.github.io/)  
  Wang, Yuping · Huang, Xiangyu · Sun, Xiaokang · Yan, Mingxuan · Xing, Shuo · Tu, Zhengzhong · Li, Jiachen  
  论文构建面向驾驶研究的数据集或评测基准。论文讨论了在UniOcc等数据或基准上的评测。  
  `Dataset` · `Benchmark` · `Occupancy`
<!-- /paper:arxiv-2503-24381 -->

<!-- paper:arxiv-2412-05435 -->
- **UniScene: Unified Occupancy-centric Driving Scene Generation** · **CVPR 2025** · [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Li_UniScene_Unified_Occupancy-centric_Driving_Scene_Generation_CVPR_2025_paper.html) · [Project](https://arlo0o.github.io/uniscene/)  
  Li, Bohan · Guo, Jiazhe · Liu, Hongsi · Zou, Yingshuang · Ding, Yikang · Chen, Xiwu · Zhu, Hu · Tan, Feiyang · Zhang, Chi · Wang, Tiancai · Zhou, Shuchang · Zhang, Li · Qi, Xiaojuan · Zhao, Hao · Yang, Mu · Zeng, Wenjun · Jin, Xin  
  UniScene 把语义占据用作共享的三维中间表示，统一生成占据序列、相机视频与 LiDAR 点云，用于构建具有多种标注的驾驶场景。  
  `LiDAR` · `Predictive World Model` · `Occupancy`
<!-- /paper:arxiv-2412-05435 -->

<!-- paper:arxiv-2512-09864 -->
- **UniUGP: Unifying Understanding, Generation, and Planing For End-to-end Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.09864)  
  Lu, Hao · Liu, Ziyang · Jiang, Guangfeng · Luo, Yuanfei · Chen, Sheng · Zhang, Yangang · Chen, Ying-Cong  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及分步推理、视觉语言动作建模、视觉语言建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Planning` · `End-to-End` · `Reasoning`
<!-- /paper:arxiv-2512-09864 -->

<!-- paper:arxiv-2502-10012 -->
- **Unlocking Efficient Vehicle Dynamics Modeling via Analytic World Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2502.10012)  
  Nachkov, Asen · Paudel, Danda Pani · Zaech, Jan-Nico · Scaramuzza, Davide · Van Gool, Luc  
  论文学习驾驶环境的状态及其演化规律，摘要涉及反事实场景。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End` · `Simulation` · `Counterfactuals` · `Physical AI`
<!-- /paper:arxiv-2502-10012 -->

<!-- paper:arxiv-2502-15672 -->
- **VaViM and VaVAM: Autonomous Driving through Video Generative Modeling** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2502.15672) · [Code](https://github.com/valeoai/VideoActionModel) · [Project](https://valeoai.github.io/vavim-vavam/)  
  Bartoccioni, Florent · Ramzi, Elias · Besnier, Victor · Venkataramanan, Shashanka · Vu, Tuan-Hung · Xu, Yihong · Chambon, Loick · Gidaris, Spyros · Odabas, Serkan · Hurych, David · Marlet, Renaud · Boulch, Alexandre · Chen, Mickael · Zablocki, Éloi · Bursuc, Andrei · Valle, Eduardo · Cord, Matthieu  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及模仿学习、时空建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2502-15672 -->

<!-- paper:arxiv-2512-02417 -->
- **Vehicle Dynamics Embedded World Models for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.02417)  
  Li, Huiqian · Pan, Wei · Zhang, Haodong · Huang, Jin · Zhong, Zhihua  
  论文学习驾驶环境的状态及其演化规律。  
  `Predictive World Model` · `Latent Dynamics` · `Physical AI`
<!-- /paper:arxiv-2512-02417 -->

<!-- paper:arxiv-2510-16729 -->
- **Vision-Centric 4D Occupancy Forecasting and Planning via Implicit Residual World Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2510.16729)  
  Mei, Jianbiao · Yang, Yu · Yang, Xuemeng · Wen, Licheng · Lv, Jiajun · Shi, Botian · Liu, Yong  
  论文建模道路环境的三维占据及其时序变化，摘要涉及鸟瞰图表征、时空占据表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model` · `Planning`
<!-- /paper:arxiv-2510-16729 -->

<!-- paper:arxiv-2505-16377 -->
- **VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2505.16377)  
  Qu, Yansong · Huang, Zilin · Sheng, Zihao · Chen, Jiancong · Leng, Yue · Labi, Samuel · Chen, Sikai  
  论文对交通参与者及其交互过程进行建模，摘要涉及视觉语言建模。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent` · `VLM` · `Reinforcement Learning`
<!-- /paper:arxiv-2505-16377 -->

<!-- paper:arxiv-2507-12762 -->
- **World Model-Based End-to-End Scene Generation for Accident Anticipation in Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2507.12762)  
  Guan, Yanchen · Liao, Haicheng · Wang, Chengyue · Liu, Xingcheng · Zhang, Jiaxun · Li, Zhenning  
  论文学习驾驶环境的状态及其演化规律，摘要涉及时空建模。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End` · `Reasoning`
<!-- /paper:arxiv-2507-12762 -->

<!-- paper:arxiv-2512-19133 -->
- **WorldRFT: Latent World Model Planning with Reinforcement Fine-Tuning for Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2512.19133)  
  Yang, Pengxuan · Lu, Ben · Xia, Zhongpu · Han, Chao · Gao, Yinfeng · Zhang, Teng · Zhan, Kun · Lang, XianPeng · Zheng, Yupeng · Zhang, Qichao  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、层级或多尺度建模。论文讨论了在nuScenes、NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `Reinforcement Learning`
<!-- /paper:arxiv-2512-19133 -->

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

<!-- paper:arxiv-2412-05337 -->
- **ACT-Bench: Towards Action Controllable World Models for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.05337) · [Code](https://github.com/turingmotors/ACT-Bench) · [Project](https://turingmotors.github.io/actbench/)  
  Arai, Hidehisa · Ishihara, Keishi · Takahashi, Tsubasa · Yamaguchi, Yu  
  论文构建面向驾驶研究的数据集或评测基准。论文讨论了在nuScenes等数据或基准上的评测。  
  `Dataset` · `Benchmark`
<!-- /paper:arxiv-2412-05337 -->

<!-- paper:arxiv-2412-13772 -->
- **An Efficient Occupancy World Model via Decoupled Dynamic Flow and Image-assisted Training** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.13772)  
  Zhang, Haiming · Xue, Ying · Yan, Xu · Zhang, Jiacheng · Qiu, Weichao · Bai, Dongfeng · Liu, Bingbing · Cui, Shuguang · Li, Zhen  
  论文建模道路环境的三维占据及其时序变化，摘要涉及点云表示、时空占据表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2412-13772 -->

<!-- paper:arxiv-2406-03877 -->
- **Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving** · **NeurIPS 2024** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) · [Code](https://github.com/Thinklab-SJTU/Bench2Drive)  
  Jia, Xiaosong · Yang, Zhenjie · Li, Qifeng · Zhang, Zhiyuan · Yan, Junchi  
  Bench2Drive 在 CARLA 中构造不同驾驶能力对应的闭环场景，让研究者分别评估端到端驾驶模型处理交互和复杂道路情境的能力。  
  `Video Generation` · `Generative World Model` · `End-to-End`
<!-- /paper:arxiv-2406-03877 -->

<!-- paper:arxiv-2407-05679 -->
- **BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2407.05679)  
  Zhang, Yumeng · Gong, Shi · Xiong, Kaixin · Ye, Xiaoqing · Li, Xiaofan · Tan, Xiao · Wang, Fan · Huang, Jizhou · Wu, Hua · Wang, Haifeng  
  BEVWorld 将相机与 LiDAR 观测编码到共享鸟瞰潜空间，再用时序扩散模型生成未来场景，以支持多种传感模态的联合预测。  
  `LiDAR` · `Predictive World Model` · `Simulation` · `BEV`
<!-- /paper:arxiv-2407-05679 -->

<!-- paper:arxiv-2311-17663 -->
- **Cam4DOcc: Benchmark for Camera-Only 4D Occupancy Forecasting in Autonomous Driving Applications** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_Cam4DOcc_Benchmark_for_Camera-Only_4D_Occupancy_Forecasting_in_Autonomous_Driving_CVPR_2024_paper.html) · [Code](https://github.com/haomo-ai/Cam4DOcc)  
  Ma, Junyi · Chen, Xieyuanli · Huang, Jiawei · Xu, Jingyi · Luo, Zhen · Xu, Jintao · Gu, Weihao · Ai, Rui · Wang, Hesheng  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及点云表示、时空占据表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `Dataset` · `Benchmark` · `End-to-End` · `Occupancy`
<!-- /paper:arxiv-2311-17663 -->

<!-- paper:arxiv-2405-09111 -->
- **CarDreamer: Open-Source Learning Platform for World Model based Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2405.09111) · [Code](https://github.com/ucd-dare/CarDreamer)  
  Gao, Dechen · Cai, Shuangyu · Zhou, Hanchu · Wang, Hang · Soltani, Iman · Zhang, Junshan  
  CarDreamer 提供基于 CARLA 的开源训练和测试环境，帮助研究者在复杂驾驶场景中使用世界模型训练强化学习策略。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2405-09111 -->

<!-- paper:arxiv-2407-15843 -->
- **CarFormer: Self-Driving with Learned Object-Centric Representations** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/753_ECCV_2024_paper.php) · [Project](https://kuis-ai.github.io/CarFormer/)  
  Hamdan, Shadi · Güney, Fatma  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `BEV`
<!-- /paper:arxiv-2407-15843 -->

<!-- paper:arxiv-2412-11673 -->
- **DINO-Foresight: Looking into the Future with DINO** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.11673) · [Project](https://dino-foresight.github.io/)  
  Karypidis, Efstathios · Kakogeorgiou, Ioannis · Gidaris, Spyros · Komodakis, Nikos  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及自监督或无监督学习、注意力或 Transformer。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2412-11673 -->

<!-- paper:arxiv-2412-09627 -->
- **Doe-1: Closed-Loop Autonomous Driving with Large World Model** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.09627) · [Code](https://github.com/wzzheng/Doe)  
  Zheng, Wenzhao · Xia, Zetian · Huang, Yuanhui · Zuo, Sicheng · Zhou, Jie · Lu, Jiwen  
  论文学习驾驶环境的状态及其演化规律，摘要涉及离散标记化、自车动作或轨迹条件、注意力或 Transformer。论文讨论了在nuScenes等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Planning`
<!-- /paper:arxiv-2412-09627 -->

<!-- paper:arxiv-2410-10429 -->
- **DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2410.10429) · [Project](https://gusongen.github.io/DOME)  
  Gu, Songen · Yin, Wei · Jin, Bu · Guo, Xiaoyang · Wang, Junming · Li, Haodong · Zhang, Qian · Long, Xiaoxiao  
  论文建模道路环境的三维占据及其时序变化，摘要涉及扩散模型、时空占据表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model` · `Diffusion`
<!-- /paper:arxiv-2410-10429 -->

<!-- paper:arxiv-2408-16647 -->
- **DriveGenVLM: Real-world Video Generation for Vision Language Model based Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2408.16647)  
  Fu, Yongjie · Jain, Anmol · Di, Xuan · Chen, Xu · Mo, Zhaobin  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及视觉语言建模。论文讨论了在Waymo Open等数据或基准上的评测。  
  `Video Generation` · `Generative World Model` · `VLM`
<!-- /paper:arxiv-2408-16647 -->

<!-- paper:arxiv-2405-04390 -->
- **DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Min_DriveWorld_4D_Pre-trained_Scene_Understanding_via_World_Models_for_Autonomous_CVPR_2024_paper.html)  
  Min, Chen · Zhao, Dawei · Xiao, Liang · Zhao, Jian · Xu, Xinli · Zhu, Zheng · Jin, Lei · Li, Jianshu · Guo, Yulan · Xing, Junliang · Jing, Liping · Nie, Yiming · Dai, Bin  
  DriveWorld 从多相机驾驶视频预训练四维场景表示。记忆状态空间模型分别学习随时间变化的动态信息和相对稳定的场景结构。  
  `Occupancy` · `Predictive World Model` · `Multi-View` · `Memory`
<!-- /paper:arxiv-2405-04390 -->

<!-- paper:arxiv-2410-10738 -->
- **DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model** · **NeurIPS 2024** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/178f4666a84ecdd61e3b85145ed56484-Abstract-Datasets_and_Benchmarks_Track.html) · [Project](https://drivingdojo.github.io/)  
  Wang, Yuqi · Cheng, Ke · He, Jiawei · Wang, Qitai · Dai, Hengchen · Chen, Yuntao · Xia, Fei · Zhang, Zhaoxiang  
  DrivingDojo 面向交互式驾驶世界模型构建视频数据集，强调复杂交通参与者的互动与跨帧演化，提供研究世界模型交互能力所需的训练与评测数据。  
  `Dataset` · `Benchmark`
<!-- /paper:arxiv-2410-10738 -->

<!-- paper:arxiv-2312-07920 -->
- **DrivingGaussian: Composite Gaussian Splatting for Surrounding Dynamic Autonomous Driving Scenes** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Zhou_DrivingGaussian_Composite_Gaussian_Splatting_for_Surrounding_Dynamic_Autonomous_Driving_Scenes_CVPR_2024_paper.html)  
  Zhou, Xiaoyu · Lin, Zhiwei · Shan, Xiaojun · Wang, Yongtao · Sun, Deqing · Yang, Ming-Hsuan  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及高斯溅射。研究目标包括用于驾驶场景复现、编辑或传感仿真。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2312-07920 -->

<!-- paper:arxiv-2412-19505 -->
- **DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.19505) · [Code](https://github.com/YvanYin/DrivingWorld)  
  Hu, Xiaotao · Jia, Mingkai · Guo, Xiaoyang · Zhang, Qian · Long, Xiao-xiao · Yin, Wei  
  DrivingWorld 用 GPT 式自回归模型建模驾驶视频，分别预测跨帧状态和帧内标记，并用掩码与损失加权减少长序列生成中的漂移。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2412-19505 -->

<!-- paper:arxiv-2411-02914 -->
- **Exploring the Interplay Between Video Generation and World Models in Autonomous Driving: A Survey** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2411.02914)  
  Fu, Ao · Zhou, Yi · Zhou, Tao · Yang, Yi · Gao, Bojun · Li, Qun · Wu, Guobin · Shao, Ling  
  本文综述面向自动驾驶的相关研究，涉及扩散模型。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `Diffusion`
<!-- /paper:arxiv-2411-02914 -->

<!-- paper:arxiv-2410-02253 -->
- **From Imitation to Exploration: End-to-end Autonomous Driving based on World Model** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2410.02253)  
  Li, Yueyuan · Jiang, Mingyang · Zhang, Songan · Yuan, Wei · Wang, Chunxiang · Yang, Ming  
  论文学习驾驶环境的状态及其演化规律，摘要涉及强化学习。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `End-to-End`
<!-- /paper:arxiv-2410-02253 -->

<!-- paper:arxiv-2403-09630 -->
- **GenAD: Generalized Predictive Model for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2403.09630)  
  Yang, Jiazhi · Gao, Shenyuan · Qiu, Yihang · Chen, Li · Li, Tianyu · Dai, Bo · Chitta, Kashyap · Wu, Penghao · Zeng, Jia · Luo, Ping · Zhang, Jun · Geiger, Andreas · Qiao, Yu · Li, Hongyang  
  GenAD 使用配有文本描述的大规模网络驾驶视频进行训练，在潜扩散模型中增加时序模块，用于预测不同驾驶环境中的未来画面。  
  `Predictive World Model` · `Latent Dynamics` · `Diffusion` · `Reasoning`
<!-- /paper:arxiv-2403-09630 -->

<!-- paper:arxiv-2411-16554 -->
- **Generating Out-Of-Distribution Scenarios Using Language Models** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2411.16554)  
  Aasi, Erfan · Nguyen, Phat · Sreeram, Shiva · Rosman, Guy · Karaman, Sertac · Rus, Daniela  
  论文搭建或改进自动驾驶仿真流程，摘要涉及大语言模型。研究目标包括用仿真场景开展规划、生成或评测。  
  `Simulation` · `Generative World Model` · `LLM`
<!-- /paper:arxiv-2411-16554 -->

<!-- paper:arxiv-2412-01407 -->
- **HoloDrive: Holistic 2D-3D Multi-Modal Street Scene Generation for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.01407)  
  Wu, Zehuan · Ni, Jingcheng · Wang, Xiaodong · Guo, Yuxin · Chen, Rui · Lu, Lewei · Dai, Jifeng · Xiong, Yuwen  
  论文建模驾驶场景的三维传感观测，摘要涉及点云表示。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2412-01407 -->

<!-- paper:arxiv-2411-10171 -->
- **Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2411.10171) · [Project](https://anantagrg.github.io/Imagine-2-Drive.github.io/)  
  Garg, Anant · Krishna, K Madhava  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及扩散模型。论文讨论了在CARLA等数据或基准上的评测。  
  `Planning` · `Decision Making` · `Diffusion`
<!-- /paper:arxiv-2411-10171 -->

<!-- paper:arxiv-2412-03934 -->
- **InfiniCube: Unbounded and Controllable Dynamic 3D Driving Scene Generation with World-Guided Video Models** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.03934) · [Project](https://research.nvidia.com/labs/toronto-ai/infinicube/)  
  Lu, Yifan · Ren, Xuanchi · Yang, Jiawei · Shen, Tianchang · Wu, Zhangjie · Gao, Jun · Wang, Yue · Chen, Siheng · Chen, Mike · Fidler, Sanja · Huang, Jiahui  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及道路地图或三维布局。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2412-03934 -->

<!-- paper:arxiv-2412-01522 -->
- **InfinityDrive: Breaking Time Limits in Driving World Models** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.01522) · [Project](https://metadrivescape.github.io/papers_project/InfinityDrive/page.html)  
  Guo, Xi · Ding, Chenjing · Dou, Haoxuan · Zhang, Xin · Tang, Weixuan · Wu, Wei  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及时空建模。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model`
<!-- /paper:arxiv-2412-01522 -->

<!-- paper:arxiv-2405-03520 -->
- **Is Sora a World Simulator? A Comprehensive Survey on General World Models and Beyond** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2405.03520)  
  Zhu, Zheng · Wang, Xiaofeng · Zhao, Wangbo · Min, Chen · Li, Bohan · Deng, Nianchen · Dou, Min · Wang, Yuqi · Shi, Botian · Wang, Kai · Zhang, Chi · You, Yang · Zhang, Zhaoxiang · Zhao, Dawei · Xiao, Liang · Zhao, Jian · Lu, Jiwen · Huang, Guan  
  本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `Simulation`
<!-- /paper:arxiv-2405-03520 -->

<!-- paper:arxiv-2409-15730 -->
- **Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2409.15730) · [Code](https://github.com/Sephirex-X/LatentDriver)  
  Xiao, Lingyu · Liu, Jiang-Jiang · Yang, Sen · Li, Xiaofan · Ye, Xiaoqing · Yang, Wankou · Wang, Jingdong  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自回归预测。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics`
<!-- /paper:arxiv-2409-15730 -->

<!-- paper:arxiv-2404-02903 -->
- **LidarDM: Generative LiDAR Simulation in a Generated World** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2404.02903) · [Code](https://github.com/vzyrianov/lidardm)  
  Zyrianov, Vlas · Che, Henry · Liu, Zhijian · Wang, Shenlong  
  论文建模驾驶场景的三维传感观测，摘要涉及点云表示。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model` · `Simulation`
<!-- /paper:arxiv-2404-02903 -->

<!-- paper:arxiv-2409-16663 -->
- **Mitigating Covariate Shift in Imitation Learning for Autonomous Vehicles Using Latent Space Generative World Models** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2409.16663)  
  Popov, Alexander · Degirmenci, Alperen · Wehr, David · Hegde, Shashank · Oldja, Ryan · Kamenev, Alexey · Douillard, Bertrand · Nistér, David · Muller, Urs · Bhargava, Ruchi · Birchfield, Stan · Smolyanskiy, Nikolai  
  论文学习驾驶环境的状态及其演化规律，摘要涉及潜空间表征、注意力或 Transformer。论文讨论了在CARLA等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Multi-View` · `Simulation`
<!-- /paper:arxiv-2409-16663 -->

<!-- paper:arxiv-2406-15349 -->
- **NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking** · **NeurIPS 2024** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32768f7faf1995026ef9821c696f3404-Abstract-Datasets_and_Benchmarks_Track.html) · [Code](https://github.com/autonomousvision/navsim)  
  Dauner, Daniel · Hallgarten, Marcel · Li, Tianyu · Weng, Xinshuo · Huang, Zhiyu · Yang, Zetong · Li, Hongyang · Gilitschenski, Igor · Ivanovic, Boris · Pavone, Marco · Geiger, Andreas · Chitta, Kashyap  
  NAVSIM 利用真实驾驶数据创建非反应式仿真评测，并用多种安全和驾驶行为指标比较候选轨迹，兼顾离线评测规模与规划表现。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2406-15349 -->

<!-- paper:arxiv-2402-06826 -->
- **Neural Rendering based Urban Scene Reconstruction for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2402.06826)  
  Shen, Shihao · Kerofsky, Louis · Kumar, Varun Ravi · Yogamani, Senthil  
  论文重建驾驶场景并支持视角变化下的渲染。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2402-06826 -->

<!-- paper:arxiv-2402-03830 -->
- **OASim: an Open and Adaptive Simulator based on Neural Rendering for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2402.03830) · [Code](https://github.com/PJLab-ADG/OASim) · [Project](https://pjlab-adg.github.io/OASim/)  
  Yan, Guohang · Pi, Jiahao · Guo, Jianfei · Luo, Zhaotong · Dou, Min · Deng, Nianchen · Huang, Qiusheng · Fu, Daocheng · Wen, Licheng · Cai, Pinlong · Gao, Xing · Cai, Xinyu · Zhang, Bo · Yang, Xuemeng · Bai, Yeqi · Zhou, Hongbin · Shi, Botian  
  论文重建驾驶场景并支持视角变化下的渲染。论文讨论了在CARLA等数据或基准上的评测。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2402-03830 -->

<!-- paper:arxiv-2409-03272 -->
- **OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2409.03272)  
  Wei, Julong · Yuan, Shanshuai · Li, Pengfei · Hu, Qingda · Gan, Zhongxue · Ding, Wenchao  
  论文学习驾驶环境的状态及其演化规律，摘要涉及视觉语言动作建模、自回归预测。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `VLA` · `Occupancy`
<!-- /paper:arxiv-2409-03272 -->

<!-- paper:arxiv-2311-16813 -->
- **Panacea: Panoramic and Controllable Video Generation for Autonomous Driving** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Wen_Panacea_Panoramic_and_Controllable_Video_Generation_for_Autonomous_Driving_CVPR_2024_paper.html) · [Project](https://panacea-ad.github.io/)  
  Wen, Yuqing · Zhao, Yucheng · Liu, Yingfei · Jia, Fan · Wang, Yanhui · Luo, Chong · Zhang, Chi · Wang, Tiancai · Sun, Xiaoyan · Zhang, Xiangyu  
  Panacea 用鸟瞰布局作为条件生成环视驾驶视频，结合四维注意力、多阶段生成与 ControlNet 保持视角和时间上的一致性。  
  `Video Generation` · `Generative World Model` · `BEV`
<!-- /paper:arxiv-2311-16813 -->

<!-- paper:arxiv-2412-08410 -->
- **Physical Informed Driving World Model** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2412.08410)  
  Yang, Zhuoran · Guo, Xi · Ding, Chenjing · Wang, Chiyu · Wu, Wei  
  论文学习驾驶环境的状态及其演化规律。  
  `Predictive World Model` · `Latent Dynamics` · `Multi-View` · `Physical AI`
<!-- /paper:arxiv-2412-08410 -->

<!-- paper:arxiv-2406-10714 -->
- **Planning with Adaptive World Models for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2406.10714) · [Project](https://arunbalajeev.github.io/world_models_planning/world_model_paper.html)  
  Vasudevan, Arun Balajee · Peri, Neehar · Schneider, Jeff · Ramanan, Deva  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及多智能体交互。论文讨论了在CARLA、nuPlan等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2406-10714 -->

<!-- paper:arxiv-2405-05956 -->
- **Probing Multimodal LLMs as World Models for Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2405.05956) · [Code](https://github.com/sreeramsa/DriveSim)  
  Sreeram, Shiva · Wang, Tsun-Hsuan · Maalouf, Alaa · Rosman, Guy · Karaman, Sertac · Rus, Daniela  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及大语言模型。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `LLM` · `Simulation` · `Dataset`
<!-- /paper:arxiv-2405-05956 -->

<!-- paper:arxiv-2409-11356 -->
- **RenderWorld: World Model with Self-Supervised 3D Label** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2409.11356)  
  Yan, Ziyang · Dong, Wenzhen · Shao, Yihua · Lu, Yuhang · Haiyang, Liu · Liu, Jingwen · Wang, Haozhe · Wang, Zhe · Wang, Yan · Remondino, Fabio · Ma, Yuexin  
  论文学习驾驶环境的状态及其演化规律，摘要涉及自监督或无监督学习。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Planning` · `End-to-End` · `Occupancy`
<!-- /paper:arxiv-2409-11356 -->

<!-- paper:arxiv-2412-12129 -->
- **SceneDiffuser: Efficient and Controllable Driving Simulation Initialization and Rollout** · **NeurIPS 2024** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/64ff8d0bf0b0fe2b872a42a0de9668f8-Abstract-Conference.html)  
  Jiang, Chiyu Max · Bai, Yijing · Cornman, Andre · Davis, Christopher · Huang, Xiukun · Jeon, Hong · Kulshrestha, Sakshum · Lambert, John · Li, Shuangyu · Zhou, Xuanyu · Fuertes, Carlos · Yuan, Chang · Tan, Mingxing · Zhou, Yin · Anguelov, Dragomir  
  论文对交通参与者及其交互过程进行建模，摘要涉及大语言模型。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent` · `Diffusion`
<!-- /paper:arxiv-2412-12129 -->

<!-- paper:arxiv-2406-09386 -->
- **SimGen: Simulator-conditioned Driving Scene Generation** · **NeurIPS 2024** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/57c5a7c83b056d74bc97b7db36bd3649-Abstract-Conference.html)  
  Zhou, Yunsong · Simon, Michael · Peng, Zhenghao · Mo, Sicheng · Zhu, Hongzi · Guo, Minyi · Zhou, Bolei  
  论文搭建或改进自动驾驶仿真流程，摘要涉及鸟瞰图表征。研究目标包括用仿真场景开展规划、生成或评测。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2406-09386 -->

<!-- paper:arxiv-2407-02797 -->
- **Solving Motion Planning Tasks with a Scalable Generative Model** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2407.02797) · [Code](https://github.com/HorizonRobotics/GUMP)  
  Hu, Yihan · Chai, Siqi · Yang, Zhening · Qian, Jingyu · Li, Kun · Shao, Wenxin · Zhang, Haichao · Xu, Wei · Liu, Qiang  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、自回归预测。论文讨论了在nuPlan等数据或基准上的评测。  
  `Planning` · `Decision Making` · `Simulation`
<!-- /paper:arxiv-2407-02797 -->

<!-- paper:arxiv-2401-01339 -->
- **Street Gaussians: Modeling Dynamic Urban Scenes with Gaussian Splatting** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/9243_ECCV_2024_paper.php) · [Code](https://github.com/zju3dv/street_gaussians) · [Project](https://zju3dv.github.io/street_gaussians/)  
  Yan, Yunzhi · Lin, Haotong · Zhou, Chenxu · Wang, Weijie · Sun, Haiyang · Zhan, Kun · Lang, Xianpeng · Zhou, Xiaowei · Peng, Sida  
  论文重建驾驶场景并支持视角变化下的渲染，摘要涉及神经辐射场、点云表示。论文讨论了在Waymo Open、KITTI等数据或基准上的评测。  
  `4D Reconstruction` · `Simulation`
<!-- /paper:arxiv-2401-01339 -->

<!-- paper:arxiv-2403-19438 -->
- **SubjectDrive: Scaling Generative Data in Autonomous Driving via Subject Control** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2403.19438) · [Project](https://subjectdrive.github.io/)  
  Huang, Binyuan · Wen, Yuqing · Zhao, Yucheng · Hu, Yaosi · Liu, Yingfei · Jia, Fan · Mao, Weixin · Wang, Tiancai · Zhang, Chi · Chen, Chang Wen · Chen, Zhenzhong · Zhang, Xiangyu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2403-19438 -->

<!-- paper:arxiv-2404-02410 -->
- **TCLC-GS: Tightly Coupled LiDAR-Camera Gaussian Splatting for Autonomous Driving** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7983_ECCV_2024_paper.php)  
  Zhao, Cheng · Sun, Su · Wang, Ruoyu · Guo, Yuliang · Wan, Jun-Jun · Huang, Zhou · Huang, Xinyu · Chen, Yingjie Victor · Ren, Liu  
  论文建模驾驶场景的三维传感观测，摘要涉及高斯溅射。论文讨论了在nuScenes、Waymo Open等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2404-02410 -->

<!-- paper:arxiv-2411-14499 -->
- **Understanding World or Predicting Future? A Comprehensive Survey of World Models** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2411.14499)  
  Ding, Jingtao · Zhang, Yunke · Shang, Yu · Feng, Jie · Zhang, Yuheng · Zong, Zefang · Yuan, Yuan · Su, Hongyuan · Li, Nian · Piao, Jinghua · Deng, Yucheng · Sukiennik, Nicholas · Gao, Chen · Xu, Fengli · Li, Yong  
  本文综述面向自动驾驶的相关研究，涉及视觉语言建模、大语言模型。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `LLM`
<!-- /paper:arxiv-2411-14499 -->

<!-- paper:arxiv-2406-01349 -->
- **Unleashing Generalization of End-to-End Autonomous Driving with Controllable Long Video Generation** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2406.01349) · [Project](https://westlake-autolab.github.io/delphi.github.io/)  
  Ma, Enhui · Zhou, Lijun · Tang, Tao · Zhang, Zhan · Han, Dong · Jiang, Junpeng · Zhan, Kun · Jia, Peng · Lang, Xianpeng · Sun, Haiyang · Lin, Di · Yu, Kaicheng  
  论文对道路场景的视觉演化进行生成或预测，摘要涉及扩散模型。研究目标包括支持模拟场景构造或未来视觉状态推演。  
  `Video Generation` · `Generative World Model` · `Planning` · `End-to-End` · `Diffusion` · `Multi-View`
<!-- /paper:arxiv-2406-01349 -->

<!-- paper:arxiv-2406-08691 -->
- **UnO: Unsupervised Occupancy Fields for Perception and Forecasting** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2406.08691)  
  Agro, Ben · Sykora, Quinlan · Casas, Sergio · Gilles, Thomas · Urtasun, Raquel  
  论文建模道路环境的三维占据及其时序变化，摘要涉及鸟瞰图表征。研究目标包括对未来场景的空间状态进行预测、生成或规划评估。  
  `Occupancy` · `Predictive World Model` · `BEV`
<!-- /paper:arxiv-2406-08691 -->

<!-- paper:arxiv-2312-17655 -->
- **Visual Point Cloud Forecasting enables Scalable Autonomous Driving** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Visual_Point_Cloud_Forecasting_enables_Scalable_Autonomous_Driving_CVPR_2024_paper.html) · [Code](https://github.com/OpenDriveLab/ViDAR)  
  Yang, Zetong · Chen, Li · Sun, Yanan · Li, Hongyang  
  论文建模驾驶场景的三维传感观测，摘要涉及点云表示。研究目标包括用于点云预测、传感仿真或场景生成。  
  `LiDAR` · `Predictive World Model`
<!-- /paper:arxiv-2312-17655 -->

<!-- paper:arxiv-2403-02622 -->
- **World Models for Autonomous Driving: An Initial Survey** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2403.02622)  
  Guan, Yanchen · Liao, Haicheng · Li, Zhenning · Hu, Jia · Yuan, Runze · Li, Yunjian · Zhang, Guohui · Xu, Chengzhong  
  本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。  
  `Survey`
<!-- /paper:arxiv-2403-02622 -->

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

<!-- paper:arxiv-2311-12320 -->
- **A Survey on Multimodal Large Language Models for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.12320)  
  Cui, Can · Ma, Yunsheng · Cao, Xu · Ye, Wenqian · Zhou, Yang · Liang, Kaizhao · Chen, Jintai · Lu, Juanwu · Yang, Zichong · Liao, Kuei-Da · Gao, Tianren · Li, Erlong · Tang, Kun · Cao, Zhipeng · Zhou, Tong · Liu, Ao · Yan, Xinrui · Mei, Shuqi · Cao, Jianguo · Wang, Ziran · Zheng, Chao  
  本文综述面向自动驾驶的相关研究，涉及视觉语言建模、大语言模型。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `LLM`
<!-- /paper:arxiv-2311-12320 -->

<!-- paper:arxiv-2311-13549 -->
- **ADriver-I: A General World Model for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.13549)  
  Jia, Fan · Mao, Weixin · Liu, Yingfei · Zhao, Yucheng · Wen, Yuqing · Zhang, Chi · Zhang, Xiangyu · Wang, Tiancai  
  论文学习驾驶环境的状态及其演化规律，摘要涉及扩散模型。论文讨论了在nuScenes等数据或基准上的评测。  
  `Predictive World Model` · `Latent Dynamics` · `Diffusion`
<!-- /paper:arxiv-2311-13549 -->

<!-- paper:arxiv-2311-18307 -->
- **Categorical Traffic Transformer: Interpretable and Diverse Behavior Prediction with Tokenized Latent** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.18307)  
  Chen, Yuxiao · Tonkens, Sander · Pavone, Marco  
  论文学习驾驶环境的状态及其演化规律，摘要涉及注意力或 Transformer。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `Predictive World Model` · `Latent Dynamics` · `Explainability`
<!-- /paper:arxiv-2311-18307 -->

<!-- paper:arxiv-2306-06344 -->
- **Language-Guided Traffic Simulation via Scene-Level Diffusion** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2306.06344)  
  Zhong, Ziyuan · Rempe, Davis · Chen, Yuxiao · Ivanovic, Boris · Cao, Yulong · Xu, Danfei · Pavone, Marco · Ray, Baishakhi  
  论文对交通参与者及其交互过程进行建模，摘要涉及扩散模型。研究目标包括生成可用于驾驶算法研究的交通场景。  
  `Simulation` · `Multi-Agent` · `Diffusion`
<!-- /paper:arxiv-2306-06344 -->

<!-- paper:arxiv-2312-09243 -->
- **OccNeRF: Advancing 3D Occupancy Prediction in LiDAR-Free Environments** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2312.09243) · [Code](https://github.com/LinShan-Bin/OccNeRF)  
  Zhang, Chubin · Yan, Juncheng · Wei, Yi · Li, Jiaxin · Liu, Li · Tang, Yansong · Duan, Yueqi · Lu, Jiwen  
  论文建模道路环境的三维占据及其时序变化，摘要涉及自监督或无监督学习。论文讨论了在nuScenes等数据或基准上的评测。  
  `Occupancy` · `Predictive World Model` · `LiDAR`
<!-- /paper:arxiv-2312-09243 -->

<!-- paper:arxiv-2308-01898 -->
- **UniSim: A Neural Closed-Loop Sensor Simulator** · **CVPR 2023** · [Paper](https://openaccess.thecvf.com/content/CVPR2023/html/Yang_UniSim_A_Neural_Closed-Loop_Sensor_Simulator_CVPR_2023_paper.html) · [Project](https://waabi.ai/research/unisim/)  
  Yang, Ze · Chen, Yun · Wang, Jingkang · Manivasagam, Sivabalan · Ma, Wei-Chiu · Yang, Anqi Joyce · Urtasun, Raquel  
  UniSim 从一段真实车辆日志构建可编辑的三维场景，将静态环境与移动对象分开建模，可渲染新自车轨迹下的相机和 LiDAR 数据，用于闭环测试。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2308-01898 -->

<!-- paper:arxiv-2308-07234 -->
- **UniWorld: Autonomous Driving Pre-training via World Models** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2308.07234)  
  Min, Chen · Zhao, Dawei · Xiao, Liang · Nie, Yiming · Dai, Bin  
  论文建模驾驶场景的三维传感观测，摘要涉及时空占据表示。论文讨论了在nuScenes等数据或基准上的评测。  
  `LiDAR` · `Predictive World Model` · `Occupancy`
<!-- /paper:arxiv-2308-07234 -->

<!-- paper:arxiv-2310-08710 -->
- **Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research** · **NeurIPS 2023** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1838feeb71c4b4ea524d0df2f7074245-Abstract-Datasets_and_Benchmarks.html) · [Code](https://github.com/waymo-research/waymax)  
  Gulino, Cole · Fu, Justin · Luo, Wenjie · Tucker, George · Bronstein, Eli · Lu, Yiren · Harb, Jean · Pan, Xinlei · Wang, Yan · Chen, Xiangyu · Co-Reyes, John D. · Agarwal, Rishabh · Roelofs, Rebecca · Lu, Yao · Montali, Nico · Mougin, Paul · Yang, Zoey · White, Brandyn · Faust, Aleksandra · McAllister, Rowan · Anguelov, Dragomir · Sapp, Benjamin  
  Waymax 将真实驾驶数据转化为可大规模并行的多智能体仿真环境，支持比较自车规划与互动交通行为，并用于训练和评测驾驶策略。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2310-08710 -->

<!-- year:2022 -->

### 2022

<!-- paper:arxiv-2210-09539 -->
- **Hierarchical Model-Based Imitation Learning for Planning in Autonomous Driving** · **arXiv 2022** · [Paper](https://arxiv.org/abs/2210.09539)  
  Bronstein, Eli · Palatucci, Mark · Notz, Dominik · White, Brandyn · Kuefler, Alex · Lu, Yiren · Paul, Supratik · Nikdel, Payam · Mougin, Paul · Chen, Hongge · Fu, Justin · Abrams, Austin · Shah, Punit · Racah, Evan · Frenkel, Benjamin · Whiteson, Shimon · Anguelov, Dragomir  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及模仿学习、层级或多尺度建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2210-09539 -->

<!-- paper:arxiv-2205-03195 -->
- **Symphony: Learning Realistic and Diverse Agents for Autonomous Driving Simulation** · **arXiv 2022** · [Paper](https://arxiv.org/abs/2205.03195)  
  Igl, Maximilian · Kim, Daewoo · Kuefler, Alex · Mougin, Paul · Shah, Punit · Shiarlis, Kyriacos · Anguelov, Dragomir · Palatucci, Mark · White, Brandyn · Whiteson, Shimon  
  论文搭建或改进自动驾驶仿真流程，摘要涉及层级或多尺度建模。研究目标包括用仿真场景开展规划、生成或评测。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-2205-03195 -->

<!-- year:2021 -->

### 2021

<!-- paper:arxiv-2106-11810 -->
- **NuPlan: A closed-loop ML-based planning benchmark for autonomous vehicles** · **arXiv 2021** · [Paper](https://arxiv.org/abs/2106.11810) · [Code](https://github.com/motional/nuplan-devkit)  
  Caesar, Holger · Kabzan, Juraj · Tan, Kok Seang · Fong, Whye Kit · Wolff, Eric · Lang, Alex · Fletcher, Luke · Beijbom, Oscar · Omari, Sammy  
  nuPlan 提供真实驾驶数据、交通智能体和规划指标，用于在闭环环境中反复评估车辆的长期规划策略。  
  `Dataset` · `Benchmark` · `Planning`
<!-- /paper:arxiv-2106-11810 -->

<!-- year:2018 -->

### 2018

<!-- paper:world-models -->
- **Recurrent World Models Facilitate Policy Evolution** · **NeurIPS 2018** · [Paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) · [Project](https://worldmodels.github.io/)  
  David Ha · Jürgen Schmidhuber  
  用生成模型学习强化学习环境的压缩时空表示，并用表示训练小型控制策略。实验展示了在模型生成的环境中训练策略并迁回原环境的可行性。  
  `Foundations` · `Latent Dynamics` · `Reinforcement Learning`
<!-- /paper:world-models -->

<!-- year:2017 -->

### 2017

<!-- paper:arxiv-1711-03938 -->
- **CARLA: An Open Urban Driving Simulator** · **CoRL 2017** · [Paper](https://proceedings.mlr.press/v78/dosovitskiy17a.html)  
  Dosovitskiy, Alexey · Ros, German · Codevilla, Felipe · Lopez, Antonio · Koltun, Vladlen  
  CARLA 开放了带道路、交通工具与多类传感器的城市驾驶环境，可配置天气和交通场景，并提供用于比较驾驶策略的仿真基准。  
  `Simulation` · `Generative World Model`
<!-- /paper:arxiv-1711-03938 -->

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

<!-- paper:arxiv-2608-10413 -->
- **DriveVLA-M0: Failure-Aware Memory Augmentation for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2608.10413) · [Code](https://github.com/ZebinX/DriveVLA-M0)  
  Xing, Zebin · Zheng, Yupeng · Chen, Qiang · Wang, Linbo · Zhang, Yichen · Yang, Pengxuan · Wang, Junli · Qian, Deheng · Ye, Xiaoqing · Han, Junyu · Pan, Yifeng · Zhang, Qichao · Zhao, Dongbin  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及检索增强。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `VLA`
<!-- /paper:arxiv-2608-10413 -->

<!-- paper:arxiv-2606-29879 -->
- **LWDrive: Layer-Wise World-Model-Guided Vision-Language Model Planning for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2606.29879)  
  Yang, Chen · Wei, Yuhao · Xu, Ze · Zou, Ziheng · Liang, Shuang · Ouyang, Delin · Qi, Lingfeng · Li, Jie · Li, Guofa  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `VLM`
<!-- /paper:arxiv-2606-29879 -->

<!-- paper:arxiv-2603-08113 -->
- **SAMoE-VLA: A Scene Adaptive Mixture-of-Experts Vision-Language-Action Model for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2603.08113)  
  You, Zihan · Liu, Hongwei · Dang, Chenxu · Wang, Zhe · Ang, Sining · Wang, Aoqi · Wang, Yan  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模、大语言模型、注意力或 Transformer。论文讨论了在nuScenes等数据或基准上的评测。  
  `Planning` · `Decision Making` · `VLA` · `LLM` · `Reasoning`
<!-- /paper:arxiv-2603-08113 -->

<!-- paper:arxiv-2610-25734 -->
- **Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.25734) · [Project](https://wj-cv.github.io/LECDrive/)  
  Wang, Jie · Li, Guang · Huang, Zhijian · Li, Jinlong · Dang, Chenxu · Ye, Hangjun · Han, Yahong · Chen, Long  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言动作建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `VLA` · `Explainability`
<!-- /paper:arxiv-2610-25734 -->

<!-- paper:arxiv-2610-11161 -->
- **VGGT-VLA-World: Intent-Conditioned 3D World Evolution for Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2610.11161)  
  Liu, Zhaoyang · Lin, Zhigui · Jiang, Kun · Li, Tianhui · Liu, Changye · Song, Ziying · Yang, Diange  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自车动作或轨迹条件。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `VLA`
<!-- /paper:arxiv-2610-11161 -->

<!-- paper:arxiv-2607-08375 -->
- **WCog-VLA: A Dual-Level World-Cognitive Vision-Language-Action Model for End-to-End Autonomous Driving** · **arXiv 2026** · [Paper](https://arxiv.org/abs/2607.08375)  
  Yan, Xuerun · Lian, Zhexi · Zhang, Nuoheng · Fang, Shiyu · Wang, Haoran · Lv, Chen · Hu, Jia · Song, Binyang  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及扩散 Transformer、多智能体交互、注意力或 Transformer。论文讨论了在NAVSIM等数据或基准上的评测。  
  `Planning` · `Decision Making` · `VLA` · `End-to-End` · `Diffusion`
<!-- /paper:arxiv-2607-08375 -->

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

<!-- paper:arxiv-2511-13297 -->
- **CorrectAD: A Self-Correcting Agentic System to Improve End-to-end Planning in Autonomous Driving** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2511.13297)  
  Ma, Enhui · Zhou, Lijun · Tang, Tao · Zhang, Jiahuan · Jiang, Junpeng · Zhang, Zhan · Han, Dong · Zhan, Kun · Zhang, Xueyang · Lang, XianPeng · Sun, Haiyang · Zhou, Xia · Lin, Di · Yu, Kaicheng  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及扩散模型。论文讨论了在nuScenes等数据或基准上的评测。  
  `Planning` · `Decision Making` · `End-to-End` · `Diffusion`
<!-- /paper:arxiv-2511-13297 -->

<!-- paper:arxiv-2312-09245 -->
- **DriveMLM: Aligning Multi-Modal Large Language Models with Behavioral Planning States for Autonomous Driving** · **Visual Intelligence 2025** · [Paper](https://arxiv.org/abs/2312.09245)  
  Cui, Erfei · Wang, Wenhai · Li, Zhiqi · Xie, Jiangwei · Zou, Haoming · Deng, Hanming · Luo, Gen · Lu, Lewei · Zhu, Xizhou · Dai, Jifeng  
  DriveMLM 将多模态大模型的输出对齐到现有行为规划器的离散状态，让模型在闭环仿真中生成驾驶决策及对应语言解释。  
  `Planning` · `Decision Making` · `LLM` · `LiDAR`
<!-- /paper:arxiv-2312-09245 -->

<!-- paper:arxiv-2403-18965 -->
- **LORD: Large Models based Opposite Reward Design for Autonomous Driving** · **WACV 2025** · [Paper](https://openaccess.thecvf.com/content/WACV2025/html/Ye_LORD_Large_Models_Based_Opposite_Reward_Design_for_Autonomous_Driving_WACV_2025_paper.html)  
  Ye, Xin · Tao, Feng · Mallik, Abhirup · Yaman, Burhaneddin · Ren, Liu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及强化学习、模仿学习。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2403-18965 -->

<!-- paper:arxiv-2502-06419 -->
- **Occ-LLM: Enhancing Autonomous Driving with Occupancy-Based Large Language Models** · **arXiv 2025** · [Paper](https://arxiv.org/abs/2502.06419)  
  Xu, Tianshuo · Lu, Hao · Yan, Xu · Cai, Yingjie · Liu, Bingbing · Chen, Yingcong  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `LLM` · `Occupancy`
<!-- /paper:arxiv-2502-06419 -->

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

<!-- paper:arxiv-2402-01105 -->
- **A Survey for Foundation Models in Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2402.01105)  
  Gao, Haoxiang · Wang, Zhongruo · Li, Yaqian · Long, Kaiwen · Yang, Ming · Shen, Yiqing  
  本文综述面向自动驾驶的相关研究，涉及大语言模型、自然语言指令。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `LLM` · `Planning` · `End-to-End` · `Simulation` · `Reasoning`
<!-- /paper:arxiv-2402-01105 -->

<!-- paper:arxiv-2406-03474 -->
- **AD-H: Language-guided Autonomous Driving with Hierarchical Agents** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2406.03474) · [Code](https://github.com/zhangzaibin/AD-H)  
  Zhang, Zaibin · Fu, Talas · Tang, Shiyu · Zhang, Yuanhang · Wang, Yifan · Wang, Lijun · Lu, Huchuan  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及多智能体交互、层级或多尺度建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2406-03474 -->

<!-- paper:arxiv-2404-06345 -->
- **AgentsCoDriver: Large Language Model Empowered Collaborative Driving with Lifelong Learning** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2404.06345)  
  Hu, Senkang · Fang, Zhengru · Fang, Zihan · Deng, Yiqin · Chen, Xianhao · Fang, Yuguang  
  论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。研究目标包括将语义、知识或上下文证据纳入自动驾驶任务。  
  `Knowledge Representation` · `Reasoning` · `LLM` · `Explainability`
<!-- /paper:arxiv-2404-06345 -->

<!-- paper:arxiv-2401-01065 -->
- **BEV-TSR: Text-Scene Retrieval in BEV Space for Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2401.01065)  
  Tang, Tao · Wei, Dafeng · Jia, Zhengyu · Gao, Tian · Cai, Changwei · Hou, Chengkai · Jia, Peng · Zhan, Kun · Sun, Haiyang · Fan, Jingchen · Zhao, Yixing · Liu, Fu · Liang, Xiaodan · Lang, Xianpeng · Wang, Yang  
  论文研究驾驶场景的推理与知识利用，摘要涉及鸟瞰图表征。论文讨论了在nuScenes等数据或基准上的评测。  
  `Knowledge Representation` · `Reasoning` · `BEV`
<!-- /paper:arxiv-2401-01065 -->

<!-- paper:arxiv-2311-11056 -->
- **Choose Your Simulator Wisely: A Review on Open-source Simulators for Autonomous Driving** · **IEEE T-IV 2024** · [Paper](https://arxiv.org/abs/2311.11056)  
  Li, Yueyuan · Yuan, Wei · Zhang, Songan · Yan, Weihao · Shen, Qiyuan · Wang, Chunxiang · Yang, Ming  
  本文综述面向自动驾驶的相关研究，整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `Simulation`
<!-- /paper:arxiv-2311-11056 -->

<!-- paper:arxiv-2402-02968 -->
- **Delving into Multi-modal Multi-task Foundation Models for Road Scene Understanding: From Learning Paradigm Perspectives** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2402.02968)  
  Luo, Sheng · Chen, Wei · Tian, Wanxin · Liu, Rui · Hou, Luanxuan · Zhang, Xiubao · Shen, Haifeng · Wu, Ruiqi · Geng, Shuyi · Zhou, Yi · Shao, Ling · Yang, Yi · Gao, Bojun · Li, Qun · Wu, Guobin  
  论文研究驾驶场景的推理与知识利用。  
  `Knowledge Representation` · `Reasoning`
<!-- /paper:arxiv-2402-02968 -->

<!-- paper:arxiv-2401-03641 -->
- **DME-Driver: Integrating Human Decision Logic and 3D Scene Perception in Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2401.03641)  
  Han, Wencheng · Guo, Dongqian · Xu, Cheng-Zhong · Shen, Jianbing  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2401-03641 -->

<!-- paper:arxiv-2403-11368 -->
- **Driving Style Alignment for LLM-powered Driver Agent** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2403.11368)  
  Yang, Ruoxuan · Zhang, Xinyue · Fernandez-Laaksonen, Anais · Ding, Xin · Gong, Jiangtao  
  论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型、自然语言指令。论文讨论了在CARLA等数据或基准上的评测。  
  `Knowledge Representation` · `Reasoning` · `LLM`
<!-- /paper:arxiv-2403-11368 -->

<!-- paper:arxiv-2310-16639 -->
- **Driving through the Concept Gridlock: Unraveling Explainability Bottlenecks in Automated Driving** · **WACV 2024** · [Paper](https://openaccess.thecvf.com/content/WACV2024/html/Echterhoff_Driving_Through_the_Concept_Gridlock_Unraveling_Explainability_Bottlenecks_in_Automated_WACV_2024_paper.html)  
  Echterhoff, Jessica · Yan, An · Han, Kyungtae · Abdelraouf, Amr · Gupta, Rohit · McAuley, Julian  
  论文研究驾驶场景中的语言理解、解释或问答。  
  `VLM` · `Scene Understanding` · `Explainability`
<!-- /paper:arxiv-2310-16639 -->

<!-- paper:arxiv-2406-03008 -->
- **DriVLMe: Enhancing LLM-based Autonomous Driving Agents with Embodied and Social Experiences** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2406.03008)  
  Huang, Yidong · Sansom, Jacob · Ma, Ziqiao · Gervits, Felix · Chai, Joyce  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。  
  `Planning` · `Decision Making` · `LLM` · `Driving Agent`
<!-- /paper:arxiv-2406-03008 -->

<!-- paper:arxiv-2402-05746 -->
- **Editable Scene Simulation for Autonomous Driving via Collaborative LLM-Agents** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Wei_Editable_Scene_Simulation_for_Autonomous_Driving_via_Collaborative_LLM-Agents_CVPR_2024_paper.html) · [Code](https://github.com/yifanlu0227/ChatSim) · [Project](https://yifanlu0227.github.io/ChatSim/)  
  Wei, Yuxi · Wang, Zi · Lu, Yifan · Xu, Chenxin · Liu, Changxing · Zhao, Hao · Chen, Siheng · Wang, Yanfeng  
  ChatSim 让用户用自然语言编辑三维驾驶场景，通过协作语言智能体解析编辑意图并调用渲染与资产工具，生成可控的多摄像头画面。  
  `Planning` · `Decision Making` · `LLM` · `Simulation`
<!-- /paper:arxiv-2402-05746 -->

<!-- paper:arxiv-2403-04593 -->
- **Embodied Understanding of Driving Scenarios** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7908_ECCV_2024_paper.php) · [Code](https://github.com/OpenDriveLab/ELM)  
  Zhou, Yunsong · Huang, Linyan · Bu, Qingwen · Zeng, Jia · Li, Tianyu · Qiu, Hang · Zhu, Hongzi · Guo, Minyi · Qiao, Yu · Li, Hongyang  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2403-04593 -->

<!-- paper:arxiv-2401-08045 -->
- **Forging Vision Foundation Models for Autonomous Driving: Challenges, Methodologies, and Opportunities** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2401.08045)  
  Yan, Xu · Zhang, Haiming · Cai, Yingjie · Guo, Jingming · Qiu, Weichao · Gao, Bin · Zhou, Kaiqiang · Zhao, Yue · Jin, Huan · Gao, Jiantao · Li, Zhen · Jiang, Lihui · Zhang, Wei · Zhang, Hongbo · Dai, Dengxin · Liu, Bingbing  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及高斯溅射、神经辐射场。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2401-08045 -->

<!-- paper:arxiv-2312-03543 -->
- **GPT-4 Enhanced Multimodal Grounding for Autonomous Driving: Leveraging Cross-Modal Attention with Large Language Models** · **Communications in Transportation Research 2024** · [Paper](https://arxiv.org/abs/2312.03543)  
  Liao, Haicheng · Shen, Huanming · Li, Zhenning · Wang, Chengyue · Li, Guofa · Bie, Yiming · Xu, Chengzhong  
  论文研究驾驶场景中的语言理解、解释或问答，摘要涉及大语言模型。研究目标包括将车辆周边的视觉或三维信息与文本描述关联。  
  `VLM` · `Scene Understanding` · `LLM` · `Visual Grounding`
<!-- /paper:arxiv-2312-03543 -->

<!-- paper:arxiv-2401-00988 -->
- **Holistic Autonomous Driving Understanding by Bird's-Eye-View Injected Multi-Modal Large Models** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Ding_Holistic_Autonomous_Driving_Understanding_by_Birds-Eye-View_Injected_Multi-Modal_Large_Models_CVPR_2024_paper.html)  
  Ding, Xinpeng · Han, Jinahua · Xu, Hang · Liang, Xiaodan · Zhang, Wei · Li, Xiaomeng  
  论文将鸟瞰视角信息注入多模态大模型，并构建 NuInstruct 多视角视频问答数据，让模型学习综合空间、时间与自车状态理解驾驶场景。  
  `Planning` · `Decision Making` · `Multi-View` · `BEV` · `Dataset`
<!-- /paper:arxiv-2401-00988 -->

<!-- paper:arxiv-2401-10314 -->
- **LangProp: A code optimization framework using Large Language Models applied to driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2401.10314) · [Code](https://github.com/shuishida/LangProp)  
  Ishida, Shu · Corrado, Gianluca · Fedoseev, George · Yeo, Hudson · Russell, Lloyd · Shotton, Jamie · Henriques, João F. · Hu, Anthony  
  论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型、强化学习。研究目标包括将语义、知识或上下文证据纳入自动驾驶任务。  
  `Knowledge Representation` · `Reasoning` · `LLM` · `Reinforcement Learning` · `Explainability`
<!-- /paper:arxiv-2401-10314 -->

<!-- paper:arxiv-2403-11057 -->
- **Large Language Models Powered Context-aware Motion Prediction in Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2403.11057)  
  Zheng, Xiaoji · Wu, Lixiu · Yan, Zhijie · Tang, Yuanrong · Zhao, Hao · Zhong, Chen · Chen, Bokui · Gong, Jiangtao  
  论文学习驾驶环境的状态及其演化规律，摘要涉及大语言模型。研究目标包括为未来场景预测或下游自动驾驶任务提供表征。  
  `LLM` · `Scene Understanding`
<!-- /paper:arxiv-2403-11057 -->

<!-- paper:arxiv-2402-01246 -->
- **LimSim++: A Closed-Loop Platform for Deploying Multimodal LLMs in Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2402.01246) · [Project](https://pjlab-adg.github.io/limsim-plus/)  
  Fu, Daocheng · Lei, Wenjie · Wen, Licheng · Cai, Pinlong · Mao, Song · Dou, Min · Shi, Botian · Qiao, Yu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `LLM`
<!-- /paper:arxiv-2402-01246 -->

<!-- paper:arxiv-2406-01587 -->
- **PlanAgent: A Multi-modal Large Language Agent for Closed-loop Vehicle Motion Planning** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2406.01587)  
  Zheng, Yupeng · Xing, Zebin · Zhang, Qichao · Jin, Bu · Li, Pengfei · Zheng, Yuhang · Xia, Zhongpu · Zhan, Kun · Lang, Xianpeng · Chen, Yaran · Zhao, Dongbin  
  PlanAgent 使用多模态语言智能体理解驾驶情境并生成运动规划策略，重点评估其在闭环以及长尾驾驶场景中的表现。  
  `Planning` · `Decision Making` · `LLM`
<!-- /paper:arxiv-2406-01587 -->

<!-- paper:arxiv-2404-04869 -->
- **Prompting Multi-Modal Tokens to Enhance End-to-End Autonomous Driving Imitation Learning with LLMs** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2404.04869)  
  Duan, Yiqun · Zhang, Qiang · Xu, Renjing  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型、模仿学习。论文讨论了在CARLA等数据或基准上的评测。  
  `Planning` · `Decision Making` · `LLM` · `End-to-End` · `LiDAR`
<!-- /paper:arxiv-2404-04869 -->

<!-- paper:arxiv-2402-10828 -->
- **RAG-Driver: Generalisable Driving Explanations with Retrieval-Augmented In-Context Learning in Multi-Modal Large Language Model** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2402.10828) · [Code](https://github.com/YuanJianhao508/RAG-Driver) · [Project](https://yuanjianhao508.github.io/RAG-Driver/)  
  Yuan, Jianhao · Sun, Shuyang · Omeiza, Daniel · Zhao, Bo · Newman, Paul · Kunze, Lars · Gadd, Matthew  
  RAG-Driver 为驾驶解释引入检索增强的上下文学习，借助相似场景与历史说明，帮助多模态模型为新场景产生更有依据的行为解释。  
  `Knowledge Representation` · `Reasoning` · `LLM`
<!-- /paper:arxiv-2402-10828 -->

<!-- paper:arxiv-2312-03661 -->
- **Reason2Drive: Towards Interpretable and Chain-based Reasoning for Autonomous Driving** · **ECCV 2024** · [Paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3786_ECCV_2024_paper.php)  
  Nie, Ming · Peng, Renyuan · Wang, Chunwei · Cai, Xinyue · Han, Jianhua · Xu, Hang · Zhang, Li  
  Reason2Drive 用驾驶视频与文本构建分步推理评测，通过对象级场景线索增强视觉语言模型，并提出面向推理链的评价指标。  
  `Knowledge Representation` · `Reasoning` · `VLM` · `Explainability` · `Dataset`
<!-- /paper:arxiv-2312-03661 -->

<!-- paper:arxiv-2407-00959 -->
- **Tokenize the World into Object-level Knowledge to Address Long-tail Events in Autonomous Driving** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2407.00959)  
  Tian, Ran · Li, Boyi · Weng, Xinshuo · Chen, Yuxiao · Schmerling, Edward · Wang, Yue · Ivanovic, Boris · Pavone, Marco  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `LLM` · `Reasoning` · `Long Tail`
<!-- /paper:arxiv-2407-00959 -->

<!-- paper:arxiv-2405-05885 -->
- **VLM-Auto: VLM-based Autonomous Driving Assistant with Human-like Behavior and Understanding for Complex Road Scenes** · **arXiv 2024** · [Paper](https://arxiv.org/abs/2405.05885) · [Code](https://github.com/ZionGo6/VLM-Auto)  
  Guo, Ziang · Yagudin, Zakhar · Lykov, Artem · Konenkov, Mikhail · Tsetserukou, Dzmitry  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。论文讨论了在CARLA等数据或基准上的评测。  
  `Planning` · `Decision Making` · `VLM`
<!-- /paper:arxiv-2405-05885 -->

<!-- paper:arxiv-2401-05577 -->
- **VLP: Vision Language Planning for Autonomous Driving** · **CVPR 2024** · [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Pan_VLP_Vision_Language_Planning_for_Autonomous_Driving_CVPR_2024_paper.html)  
  Pan, Chenbin · Yaman, Burhaneddin · Nesti, Tommaso · Mallik, Abhirup · Allievi, Alessandro G · Velipasalar, Senem · Ren, Liu  
  VLP 将语言提供的场景语义用于驾驶规划，探索语言监督对视觉表示、长尾场景理解和自车运动预测的帮助。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2401-05577 -->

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

<!-- paper:arxiv-2311-10813 -->
- **A Language Agent for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.10813)  
  Mao, Jiageng · Ye, Junjie · Qian, Yuxi · Pavone, Marco · Wang, Yue  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及分步推理、大语言模型。论文讨论了在nuScenes等数据或基准上的评测。  
  `Planning` · `Decision Making` · `LLM` · `Reasoning` · `Explainability`
<!-- /paper:arxiv-2311-10813 -->

<!-- paper:arxiv-2310-20650 -->
- **Addressing Limitations of State-Aware Imitation Learning for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.20650)  
  Cultrera, Luca · Becattini, Federico · Seidenari, Lorenzo · Pala, Pietro · Del Bimbo, Alberto  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及注意力或 Transformer。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2310-20650 -->

<!-- paper:arxiv-2311-12144 -->
- **Applications of Large Scale Foundation Models for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.12144)  
  Huang, Yu · Chen, Yue · Li, Zhu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `LLM` · `Simulation`
<!-- /paper:arxiv-2311-12144 -->

<!-- paper:arxiv-2310-10357 -->
- **BEVGPT: Generative Pre-trained Large Model for Autonomous Driving Prediction, Decision-Making, and Planning** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.10357)  
  Wang, Pengqin · Zhu, Meixin · Lu, Hongliang · Zhong, Hui · Chen, Xianda · Shen, Shaojie · Wang, Xuesong · Wang, Yinhai  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及鸟瞰图表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `BEV`
<!-- /paper:arxiv-2310-10357 -->

<!-- paper:arxiv-2309-05282 -->
- **Can you text what is happening? Integrating pre-trained language encoders into trajectory prediction models for autonomous driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2309.05282)  
  Keysan, Ali · Look, Andreas · Kosman, Eitan · Gürsun, Gonca · Wagner, Jörg · Yao, Yu · Rakitsch, Barbara  
  论文研究自动驾驶中的决策、轨迹规划或动作生成。论文讨论了在nuScenes等数据或基准上的评测。  
  `Planning` · `Decision Making`
<!-- /paper:arxiv-2309-05282 -->

<!-- paper:arxiv-2209-10767 -->
- **DRAMA: Joint Risk Localization and Captioning in Driving** · **WACV 2023** · [Paper](https://openaccess.thecvf.com/content/WACV2023/html/Malla_DRAMA_Joint_Risk_Localization_and_Captioning_in_Driving_WACV_2023_paper.html)  
  Malla, Srikanth · Choi, Chiho · Dwivedi, Isht · Choi, Joon Hee · Li, Jiachen  
  DRAMA 让模型同时定位可能影响自车行为的风险对象，并用自然语言说明风险原因。数据集标注了对象位置、场景问题和自由文本描述。  
  `VLM` · `Scene Understanding`
<!-- /paper:arxiv-2209-10767 -->

<!-- paper:arxiv-2310-17642 -->
- **Drive Anywhere: Generalizable End-to-end Autonomous Driving with Multi-modal Foundation Models** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.17642) · [Project](https://drive-anywhere.github.io/)  
  Wang, Tsun-Hsuan · Maalouf, Alaa · Xiao, Wei · Ban, Yutong · Amini, Alexander · Rosman, Guy · Karaman, Sertac · Rus, Daniela  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及潜空间表征。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `End-to-End` · `Simulation`
<!-- /paper:arxiv-2310-17642 -->

<!-- paper:arxiv-2309-10228 -->
- **Drive as You Speak: Enabling Human-Like Interaction with Large Language Models in Autonomous Vehicles** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2309.10228)  
  Cui, Can · Ma, Yunsheng · Cao, Xu · Ye, Wenqian · Wang, Ziran  
  论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。研究目标包括将语义、知识或上下文证据纳入自动驾驶任务。  
  `Knowledge Representation` · `Reasoning` · `LLM`
<!-- /paper:arxiv-2309-10228 -->

<!-- paper:arxiv-2307-07162 -->
- **Drive Like a Human: Rethinking Autonomous Driving with Large Language Models** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2307.07162)  
  Fu, Daocheng · Li, Xin · Wen, Licheng · Dou, Min · Cai, Pinlong · Shi, Botian · Qiao, Yu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `LLM`
<!-- /paper:arxiv-2307-07162 -->

<!-- paper:arxiv-2310-01957 -->
- **Driving with LLMs: Fusing Object-Level Vector Modality for Explainable Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.01957)  
  Chen, Long · Sinavski, Oleg · Hünermann, Jan · Karnsund, Alice · Willmott, Andrew James · Birch, Danny · Maund, Daniel · Shotton, Jamie  
  论文研究驾驶场景中的语言理解、解释或问答，摘要涉及大语言模型。研究目标包括将车辆周边的视觉或三维信息与文本描述关联。  
  `VLM` · `Scene Understanding` · `LLM`
<!-- /paper:arxiv-2310-01957 -->

<!-- paper:arxiv-2312-06351 -->
- **Evaluation of Large Language Models for Decision Making in Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2312.06351)  
  Tanahashi, Kotaro · Inoue, Yuichi · Yamaguchi, Yu · Yaginuma, Hidetatsu · Shiotsuka, Daiki · Shimatani, Hiroyuki · Iwamasa, Kohei · Inoue, Yoshiaki · Yamaguchi, Takafumi · Igari, Koki · Horinouchi, Tsukasa · Tokuhiro, Kento · Tokuchi, Yugo · Aoki, Shunsuke  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型、交通规范。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `LLM` · `Traffic Rules`
<!-- /paper:arxiv-2312-06351 -->

<!-- paper:arxiv-2309-05186 -->
- **HiLM-D: Enhancing MLLMs with Multi-Scale High-Resolution Details for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2309.05186)  
  Ding, Xinpeng · Han, Jianhua · Xu, Hang · Zhang, Wei · Li, Xiaomeng  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模、大语言模型、层级或多尺度建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `Explainability`
<!-- /paper:arxiv-2309-05186 -->

<!-- paper:arxiv-2311-08206 -->
- **Human-Centric Autonomous Systems With LLMs for User Command Reasoning** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.08206)  
  Yang, Yi · Zhang, Qingwen · Li, Ci · Marta, Daniel Simões · Batool, Nazre · Folkesson, John  
  论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。研究目标包括将语义、知识或上下文证据纳入自动驾驶任务。  
  `Knowledge Representation` · `Reasoning` · `LLM`
<!-- /paper:arxiv-2311-08206 -->

<!-- paper:arxiv-2309-04379 -->
- **Language Prompt for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2309.04379)  
  Wu, Dongming · Han, Wencheng · Liu, Yingfei · Wang, Tiancai · Xu, Cheng-zhong · Zhang, Xiangyu · Shen, Jianbing  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及自然语言指令、注意力或 Transformer。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `Multi-View`
<!-- /paper:arxiv-2309-04379 -->

<!-- paper:arxiv-2401-00125 -->
- **LLM-Assist: Enhancing Closed-Loop Planning with Language-Based Reasoning** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2401.00125) · [Project](https://llmassist.github.io/)  
  Sharan, S P · Pittaluga, Francesco · G, Vijay Kumar B · Chandraker, Manmohan  
  论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。论文讨论了在nuPlan等数据或基准上的评测。  
  `Knowledge Representation` · `Reasoning` · `LLM` · `Planning`
<!-- /paper:arxiv-2401-00125 -->

<!-- paper:arxiv-2312-04008 -->
- **Natural-language-driven Simulation Benchmark and Copilot for Efficient Production of Object Interactions in Virtual Road Scenes** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2312.04008)  
  Yang, Kairui · Guo, Zihao · Lin, Gengjie · Dong, Haotian · Zuo, Die · Peng, Jibin · Huang, Zhao · Xu, Zhecheng · Li, Fupeng · Bai, Ziyun · Lin, Di  
  论文构建面向驾驶研究的数据集或评测基准，摘要涉及自然语言指令。研究目标包括用统一任务与数据条件比较相关模型。  
  `Dataset` · `Benchmark` · `Simulation`
<!-- /paper:arxiv-2312-04008 -->

<!-- paper:arxiv-2312-06352 -->
- **NuScenes-MQA: Integrated Evaluation of Captions and QA for Autonomous Driving Datasets using Markup Annotations** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2312.06352) · [Code](https://github.com/turingmotors/NuScenes-MQA)  
  Inoue, Yuichi · Yada, Yuki · Tanahashi, Kotaro · Yamaguchi, Yu  
  论文研究驾驶场景中的语言理解、解释或问答，摘要涉及视觉语言建模。研究目标包括将车辆周边的视觉或三维信息与文本描述关联。  
  `VLM` · `Scene Understanding` · `Dataset`
<!-- /paper:arxiv-2312-06352 -->

<!-- paper:arxiv-2305-14836 -->
- **NuScenes-QA: A Multi-modal Visual Question Answering Benchmark for Autonomous Driving Scenario** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2305.14836)  
  Qian, Tianwen · Chen, Jingjing · Zhuo, Linhai · Jiao, Yang · Jiang, Yu-Gang  
  NuScenes-QA 将自动驾驶场景中的多模态观测与自然语言问题配对，覆盖对象、数量、状态及比较等问答，并提供相关基线。  
  `Dataset` · `Benchmark`
<!-- /paper:arxiv-2305-14836 -->

<!-- paper:arxiv-2311-05332 -->
- **On the Road with GPT-4V(ision): Early Explorations of Visual-Language Model on Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2311.05332)  
  Wen, Licheng · Yang, Xuemeng · Fu, Daocheng · Wang, Xiaofeng · Cai, Pinlong · Li, Xin · Ma, Tao · Li, Yingxuan · Xu, Linran · Shang, Dengke · Zhu, Zheng · Sun, Shaoyan · Bai, Yeqi · Cai, Xinyu · Dou, Min · Hu, Shuanglu · Shi, Botian · Qiao, Yu  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及视觉语言建模。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `VLM` · `Reasoning`
<!-- /paper:arxiv-2311-05332 -->

<!-- paper:arxiv-2312-09397 -->
- **Personalized Autonomous Driving with Large Language Models: Field Experiments** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2312.09397)  
  Cui, Can · Yang, Zichong · Zhou, Yupeng · Ma, Yunsheng · Lu, Juanwu · Li, Lingxi · Chen, Yaobin · Panchal, Jitesh · Wang, Ziran  
  论文研究自动驾驶中的决策、轨迹规划或动作生成，摘要涉及大语言模型。研究目标包括将所学场景表示用于驾驶策略或轨迹评估。  
  `Planning` · `Decision Making` · `LLM`
<!-- /paper:arxiv-2312-09397 -->

<!-- paper:arxiv-2405-02288 -->
- **Prospective Role of Foundation Models in Advancing Autonomous Vehicles** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2405.02288)  
  Wu, Jianhua · Gao, Bingzhao · Gao, Jincheng · Yu, Jianhao · Chu, Hongqing · Yu, Qiankun · Gong, Xun · Chang, Yi · Tseng, H. Eric · Chen, Hong · Chen, Jie  
  论文研究驾驶场景的推理与知识利用，摘要涉及自监督或无监督学习、自然语言指令。研究目标包括将语义、知识或上下文证据纳入自动驾驶任务。  
  `Knowledge Representation` · `Reasoning`
<!-- /paper:arxiv-2405-02288 -->

<!-- paper:arxiv-2309-06597 -->
- **Rank2Tell: A Multimodal Driving Dataset for Joint Importance Ranking and Reasoning** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2309.06597) · [Project](https://usa.honda-ri.com/rank2tell)  
  Sachdeva, Enna · Agarwal, Nakul · Chundi, Suhas · Roelofs, Sean · Li, Jiachen · Kochenderfer, Mykel · Choi, Chiho · Dariush, Behzad  
  Rank2Tell 为道路场景中的多个对象标注重要性排序及自然语言理由，结合图像、点云与自车视角，为重要目标识别与解释提供共同基准。  
  `Dataset` · `Benchmark` · `Reasoning`
<!-- /paper:arxiv-2309-06597 -->

<!-- paper:arxiv-2310-08034 -->
- **Receive, Reason, and React: Drive as You Say with Large Language Models in Autonomous Vehicles** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.08034)  
  Cui, Can · Ma, Yunsheng · Cao, Xu · Ye, Wenqian · Wang, Ziran  
  论文研究驾驶场景的推理与知识利用，摘要涉及大语言模型。研究目标包括将语义、知识或上下文证据纳入自动驾驶任务。  
  `Knowledge Representation` · `Reasoning` · `LLM`
<!-- /paper:arxiv-2310-08034 -->

<!-- paper:arxiv-2303-03366 -->
- **Referring Multi-Object Tracking** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2303.03366) · [Code](https://github.com/wudongming97/RMOT)  
  Wu, Dongming · Han, Wencheng · Wang, Tiancai · Dong, Xingping · Zhang, Xiangyu · Shen, Jianbing  
  论文将自然语言指代引入多目标跟踪，让模型在连续驾驶画面中跟踪符合描述的多个目标，并在 KITTI 上构建了带语言表达的 Refer-KITTI 基准。  
  `Visual Grounding` · `Dataset` · `Benchmark` · `Scene Understanding`
<!-- /paper:arxiv-2303-03366 -->

<!-- paper:arxiv-2309-13193 -->
- **SurrealDriver: Designing LLM-powered Generative Driver Agent Framework based on Human Drivers' Driving-thinking Data** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2309.13193)  
  Jin, Ye · Yang, Ruoxuan · Yi, Zhijie · Shen, Xiaoxi · Peng, Huiling · Liu, Xiaoan · Qin, Jingli · Li, Jiayang · Xie, Jintao · Gao, Peizhong · Zhou, Guyue · Gong, Jiangtao  
  论文研究驾驶场景的推理与知识利用，摘要涉及分步推理、大语言模型、自然语言指令。研究目标包括将语义、知识或上下文证据纳入自动驾驶任务。  
  `Knowledge Representation` · `Reasoning` · `LLM` · `Driving Agent`
<!-- /paper:arxiv-2309-13193 -->

<!-- paper:arxiv-2310-02251 -->
- **Talk2BEV: Language-enhanced Bird's-eye View Maps for Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.02251) · [Code](https://github.com/llmbev/talk2bev) · [Project](https://llmbev.github.io/talk2bev/)  
  Choudhary, Tushar · Dewangan, Vikrant · Chandhok, Shivam · Priyadarshan, Shubham · Jain, Anushka · Singh, Arun K. · Srivastava, Siddharth · Jatavallabhula, Krishna Murthy · Krishna, K. Madhava  
  Talk2BEV 在鸟瞰场景表示中融合图像和语言信息，使视觉语言模型能回答关于场景空间关系和驾驶决策的问题，并提供基于 nuScenes 的评测。  
  `Planning` · `Decision Making` · `BEV`
<!-- /paper:arxiv-2310-02251 -->

<!-- paper:arxiv-2312-04316 -->
- **Towards Knowledge-driven Autonomous Driving** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2312.04316)  
  Li, Xin · Bai, Yeqi · Cai, Pinlong · Wen, Licheng · Fu, Daocheng · Zhang, Bo · Yang, Xuemeng · Cai, Xinyu · Ma, Tao · Guo, Jianfei · Gao, Xing · Dou, Min · Li, Yikang · Shi, Botian · Liu, Yong · He, Liang · Qiao, Yu  
  论文总结知识驱动自动驾驶的三个组成部分，包括数据集与评测、交互环境和驾驶智能体，并讨论如何把知识与推理接入现有驾驶系统。  
  `Knowledge Representation` · `Reasoning`
<!-- /paper:arxiv-2312-04316 -->

<!-- paper:arxiv-2310-14414 -->
- **Vision Language Models in Autonomous Driving: A Survey and Outlook** · **arXiv 2023** · [Paper](https://arxiv.org/abs/2310.14414)  
  Zhou, Xingcheng · Liu, Mingyu · Yurtsever, Ekim · Zagar, Bare Luka · Zimmer, Walter · Cao, Hu · Knoll, Alois C.  
  本文综述面向自动驾驶的相关研究，涉及视觉语言建模。文章整理该方向的代表性问题及后续研究挑战。  
  `Survey` · `VLM` · `Planning` · `End-to-End`
<!-- /paper:arxiv-2310-14414 -->

<!-- year:2019 -->

### 2019

<!-- paper:talk2car -->
- **Talk2Car: Taking Control of Your Self-Driving Car** · **EMNLP-IJCNLP 2019** · [Paper](https://aclanthology.org/D19-1215/) · [Project](https://macchina-ai.cs.kuleuven.be/)  
  Deruyttere, Thierry · Vandenhende, Simon · Grujicic, Dusan · Van Gool, Luc · Moens, Marie-Francine  
  把自然语言乘客指令与街景中所指对象配对，建立自动驾驶环境中的视觉指代数据集。论文比较相关数据集，并用视觉定位基线评估自然语言指代的难度。  
  `Dataset` · `Benchmark` · `Visual Grounding` · `Scene Understanding`
<!-- /paper:talk2car -->

<!-- paper:arxiv-1904-12634 -->
- **DADA-2000: Can Driving Accident be Predicted by Driver Attention? Analyzed by A Benchmark** · **arXiv 2019** · [Paper](https://arxiv.org/abs/1904.12634)  
  Fang, Jianwu · Yan, Dingxin · Qiao, Jiahuan · Xue, Jianru · Wang, He · Li, Sen  
  DADA-2000 同时标注交通事故视频和驾驶员注意线索，用于研究事故发生前后驾驶者关注哪些道路对象以及这些线索能否辅助风险预测。  
  `Dataset` · `Benchmark` · `Scene Understanding`
<!-- /paper:arxiv-1904-12634 -->

<!-- paper:arxiv-1911-06978 -->
- **Grounding Human-to-Vehicle Advice for Self-driving Vehicles** · **CVPR 2019** · [Paper](https://openaccess.thecvf.com/content_CVPR_2019/html/Kim_Grounding_Human-To-Vehicle_Advice_for_Self-Driving_Vehicles_CVPR_2019_paper.html)  
  Kim, Jinkyu · Misu, Teruhisa · Chen, Yi-Ting · Tawari, Ashish · Canny, John  
  将人提供的自然语言驾驶建议编码进车辆控制模型，并把面向驾驶目标的建议和指向视觉刺激的提醒分别处理。论文使用驾驶视频和人工建议，评估语言输入对驾驶行为和视觉注意的影响。  
  `Planning` · `Decision Making` · `End-to-End`
<!-- /paper:arxiv-1911-06978 -->

<!-- paper:arxiv-1705-03854 -->
- **Predicting the Driver's Focus of Attention: the DR(eye)VE Project** · **IEEE TPAMI 2019** · [Paper](https://arxiv.org/abs/1705.03854)  
  Palazzi, Andrea · Abati, Davide · Calderara, Simone · Solera, Francesco · Cucchiara, Rita  
  DR(eye)VE 为实拍驾驶画面提供驾驶员眼动标注，研究如何结合道路视频中的多种线索预测驾驶员的关注区域。  
  `Dataset` · `Scene Understanding` · `Visual Grounding`
<!-- /paper:arxiv-1705-03854 -->

<!-- year:2018 -->

### 2018

<!-- paper:arxiv-1807-11546 -->
- **Textual Explanations for Self-Driving Vehicles** · **ECCV 2018** · [Paper](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Jinkyu_Kim_Textual_Explanations_for_ECCV_2018_paper.php) · [Code](https://github.com/JinkyuKimUCB/explainable-deep-driving)  
  Kim, Jinkyu · Rohrbach, Anna · Darrell, Trevor · Canny, John · Akata, Zeynep  
  论文训练驾驶模型同时产生车辆控制与自然语言解释，并通过自车注意和解释注意之间的对齐，让解释与模型用于驾驶决策的视觉线索相关。  
  `VLM` · `Scene Understanding`
<!-- /paper:arxiv-1807-11546 -->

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

