"""Conservative abstract-based classification and Chinese fallback summaries."""
import re

from library import DATA, read_json

SENTENCES = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")
RETRACTED = re.compile(r"\b(?:withdrawn by|(?:paper|submission) (?:has been |was )?withdrawn|retracted)\b", re.I)
EXAMPLE = re.compile(r"\([^()]{0,120}(?:e\.g\.|for example|such as)[^()]{0,140}\)", re.I)
APPLICATION_EXAMPLE = re.compile(r"\b(?:potential |possible )?applications? (?:like|such as|including|include)\b", re.I)
PRIOR_WORK = re.compile(r"^(?:existing|prior|previous)\s+.{0,80}\b(?:methods|approaches|work|studies|models)\b", re.I)
RESOURCE_USAGE = re.compile(r"\b(?:using|based on|built on|trained on|evaluated on|tested on|for the|on the)\b", re.I)
TECHNIQUES = (
    (r"\bprivileged self[- ]distillation\b", "利用训练阶段的特权信息进行自蒸馏"),
    (r"\bspeculative (?:trajectory )?decoding\b", "用投机解码加速候选轨迹生成"),
    (r"\b(?:causal model|autoregressive model).{0,100}\bdistill\w*\b", "通过蒸馏得到可自回归生成的驾驶视频模型"),
    (r"\b(?:align\w*|aligns) (?:the )?4D geometric representation.{0,90}\btextual semantics\b", "对齐 4D 几何表示与文本语义"),
    (r"\bdiffusion transformer\b", "使用扩散 Transformer"),
    (r"\bflow matching\b", "使用流匹配"),
    (r"\bcross[- ]view attention\b", "用跨视角注意力处理不同相机视图"),
    (r"\bvector quanti[sz]ation\b", "用向量量化表示模型输入"),
)


class RuleScreen:
    def __init__(self, config=None):
        config = config or read_json(DATA / "relevance_rules.json")
        self.domain = re.compile(config["domain"], re.I)
        self.contribution = re.compile(config["contribution"], re.I)
        self.rules = [(rule, re.compile(rule["method_pattern"], re.I), re.compile(rule["task_pattern"], re.I))
                      for rule in config["rules"]]
        self.tags = [(tag, re.compile(regex, re.I)) for tag, regex in config["optional_tags"].items()]

    def assess(self, abstract, active):
        if not abstract or len(abstract) < 230:
            return {"status": "insufficient_abstract"}
        sentences = SENTENCES.split(abstract)
        driving = next((match for sentence in sentences
                        if not APPLICATION_EXAMPLE.search(sentence) and not PRIOR_WORK.search(sentence)
                        if (match := self.domain.search(EXAMPLE.sub("", sentence)))), None)
        if not driving:
            return {"status": "driving_context_uncertain"}
        # Require the method near a self-described contribution, not solely in related work.
        claims = [(sentence, index) for index, sentence in enumerate(sentences)
                  if self.contribution.search(sentence)]
        scored = []
        for rule, method, task in self.rules:
            if rule["category"] not in active or not (task_evidence := task.search(abstract)):
                continue
            for sentence, index in claims:
                own_claim = self.contribution.search(sentence)
                contribution = sentence[own_claim.start():]
                evidence = method.search(contribution)
                follow_up = method.search(sentences[index + 1]) if index + 1 < len(sentences) else None
                if rule["category"] == "datasets-simulation":
                    if not evidence or RESOURCE_USAGE.search(contribution[:evidence.start()]):
                        continue
                if evidence or (follow_up and task.search(sentence)):
                    priority = (int(bool(evidence)) * 2) + int(bool(task.search(sentence)))
                    scored.append((priority, rule, (evidence or follow_up)[0], task_evidence[0]))
                    break
        if not scored:
            return {"status": "method_or_contribution_uncertain"}
        scored.sort(key=lambda item: -item[0])
        score, rule, method, task = scored[0]
        if any(item[0] == score and item[1]["category"] != rule["category"] for item in scored[1:]):
            return {"status": "cross_category_uncertain"}
        tags = list(dict.fromkeys(rule["tags"] + [tag for tag, pattern in self.tags if pattern.search(abstract)]))
        technique = next((phrase for pattern, phrase in TECHNIQUES if re.search(pattern, abstract, re.I)), None)
        detail = f"其中，作者{technique}。" if technique else ""
        summary = (f'论文研究{rule["problem_zh"]}，主要方法是{rule["method_zh"]}。'
                   f'其主要工作是{rule["contribution_zh"]}。{detail}')
        return {"status": "relevant", "category": rule["category"], "tags": tags[:7],
                "summary_zh": summary, "problem_zh": rule["problem_zh"], "method_zh": rule["method_zh"],
                "evidence_terms": [driving[0], method, task]}

