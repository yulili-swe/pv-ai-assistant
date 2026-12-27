# Glossary 术语表

Bilingual glossary built up during the project: every technical term and
abbreviation gets its English full form, for interview-ready vocabulary.

## Retrieval 检索
- 词法检索 — lexical retrieval (matching on surface word forms)
- 语义检索 — semantic retrieval (matching on meaning via vectors)
- 混合检索 — hybrid search (lexical + semantic combined)
- 基线 — baseline (the reference system improvements are measured against)
- 召回 — recall (fraction of correct answers that are retrieved)
- 重排序 — reranking (second-stage reordering of candidates)
- 交叉编码器 — cross-encoder (model that scores query–document pairs jointly)
- 嵌入 / 向量嵌入 — embedding (dense vector representation of text)
- 词频 — TF, term frequency
- 逆文档频率 — IDF, inverse document frequency
- 长度归一化 — length normalization
- 词干提取 — stemming (reducing words to a root form, e.g. dizzy/dizziness)
- 归一化 — normalization (canonicalizing spelling/case/forms)
- 引用溯源 — grounding / citation (tying outputs to source evidence)
- 分块 — chunking (splitting documents for indexing)

## Evaluation 评估
- 评估框架 — eval harness (repeatable evaluation runner)
- 标注评估集 — labeled evaluation set
- 前 k 准确率 — accuracy@k (correct answer within top k)
- 平均倒数排名 — MRR, mean reciprocal rank
- 消融实验 — ablation study (removing one component to measure its effect)
- 错误分类 — error taxonomy
- 以大模型为裁判 — LLM-as-judge

## Agents 智能体
- 智能体工作流 — agentic workflow
- 工具调用 — tool use / function calling
- 人工确认节点 — human-confirmation node (human-in-the-loop checkpoint)
- 护栏 — guardrails
- 失败回退 — fallback (degrading to a manual/safe path)

## Pharmacovigilance 药物安全
- 药物安全 / 药物警戒 — pharmacovigilance (PV)
- 个例安全报告 — ICSR, Individual Case Safety Report
- 不良反应 — adverse event / adverse reaction
- 因果评估 — causality assessment
- 病例叙述 — case narrative
- 适应症 — indication
- 停药后反应消退 — dechallenge; 再次给药后重现 — rechallenge
