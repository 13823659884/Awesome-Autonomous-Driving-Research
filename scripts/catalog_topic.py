"""Cross-topic tags grounded in a paper's title and verified abstract."""
import re

PHYSICAL_DOMAIN = re.compile(
    r"vehicle dynamics|vehicle state estimat|sideslip|t[yi]re[ –-]road|"
    r"road friction|vehicle parameter identif|lateral dynamics|yaw stability|"
    r"车辆动力学|车辆状态估计|侧偏角|胎路|横摆稳定", re.I
)
PHYSICS_LEARNING = re.compile(
    r"physics[ –-](?:informed|guided|constrained) (?:neural|learning|machine learning|adaptive)|"
    r"physics[ –-]data|neural differential equations?|koopman|differentiable physics|"
    r"decoupled residual learning|residual dynamics|物理信息神经|物理[与和数据驱动]+融合", re.I
)
WORLD = re.compile(
    r"\bworld (?:models?|modeling|simulators?)\b|\b(?:occupancy|lidar|point cloud|visual) forecast|"
    r"\b(?:driving|multi.view) video|scene (?:generation|reconstruction)|世界模型", re.I
)
SURVEY = re.compile(r"\b(?:survey|review|tutorial|foundations|bibliography|perspective)\b|综述|研究进展", re.I)
PHYSICAL_MECHANISM = re.compile(
    r"(?:kinematics.aware|physics.guided|physics.informed|physical consisten\w*|"
    r"physical constraint|(?:explicit|embedded|incorporat\w*)[^.]{0,70}(?:vehicle dynamics|physics engine))",
    re.I,
)
MECHANISM_CLAIM = re.compile(
    r"\b(?:we (?:propose|introduce|present|incorporate|embed|enforce)|"
    r"(?:our|the proposed) (?:model|method|framework))\b[^.]{0,180}", re.I
)
PHYSICS_AWARE = "Physics-Aware World Models"


def contextual_tags(title, abstract, tags):
    result = list(dict.fromkeys(tag for tag in tags if tag != PHYSICS_AWARE))
    if PHYSICAL_DOMAIN.search(title) and "Vehicle Dynamics" not in result:
        result.append("Vehicle Dynamics")
    if PHYSICS_LEARNING.search(title) and "Physics-Informed Learning" not in result:
        result.append("Physics-Informed Learning")
    if WORLD.search(title) and not SURVEY.search(title) and (
        PHYSICAL_MECHANISM.search(title)
        or any(PHYSICAL_MECHANISM.search(claim[0]) for claim in MECHANISM_CLAIM.finditer(abstract))
    ):
        result.append(PHYSICS_AWARE)
    return result
