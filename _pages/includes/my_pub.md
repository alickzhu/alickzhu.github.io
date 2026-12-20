# 📝 Publications

(* Equal contribution, † Corresponding author)

## 💻 Code Intelligence

<div class='paper-box' id='paper-syntaxbpe'><div class='paper-box-image'><div><div class="badge">ICLR-2027</div><img class="paper-image-wide" src='/images/papers/syntaxbpe.png' alt="Overview of the two-stage SyntaxBPE tokenizer construction process" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[SyntaxBPE: Learning Which Code Boundaries to Cross](https://openreview.net/forum?id=sFUbqvhx3m) <br>
**Qinglin Zhu**, Zhenghao Lin, Yeyun Gong, Yulan He, Lin Gui, Weizhu Chen.

- Learns which code boundaries BPE merges can cross and uses program structure to build a tokenizer that runs without a parser.<br>
- Improves code generation over GPT-style tokenizers in experiments with 1B, 3B, and 7B code language models.
</div>
</div>

<div class='paper-box' id='paper-clean-pr'><div class='paper-box-image'><div><div class="badge">ICML-2026</div><img src='/images/papers/pull-requests.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Pull Requests as a Training Signal for Repo-Level Code Editing](https://arxiv.org/abs/2602.07457) <br>
**Qinglin Zhu**, Tianyu Chen, Shuai Lu, Lei Ji, Runcong Zhao, Murong Ma, Xiangxiang Dai, Yulan He, Lin Gui, Peng Cheng, Yeyun Gong.

- Introduces Clean-PR, a pipeline that converts noisy PR diffs into structured edit blocks, yielding 2M training samples across 12 languages.<br>
- Achieves +13.6% on SWE-bench Lite and +12.3% on SWE-bench Verified, demonstrating the value of real-world PRs for repo-level code editing.
</div>
</div>

- ``NeurIPS-2026`` <a id="paper-patches-to-trajectories" href="https://arxiv.org/abs/2605.21996">From Patches to Trajectories: Privileged Process Supervision for Software-Engineering Agents</a> <br>
  Murong Ma, Tianyu Chen, Yun Lin, Shuai Lu, **Qinglin Zhu**, Yeyun Gong, Zhiyong Huang, Peng Cheng, Yan Lu, Jin Song Dong.
- ``ASE-2026`` [Synthesizing File-Level Data for Unit Test Generation with Chain-of-Thoughts via Self-Debugging](https://arxiv.org/abs/2602.03181) <br>
  Ziyue Hua, Tianyu Chen, Yeyun Gong, Shuai Lu, Peng Cheng, **Qinglin Zhu**, et al.

## 🤔 LLM Reasoning, Decoding & Reliability

<div class='paper-box' id='paper-lrd'><div class='paper-box-image'><div><div class="badge">NeurIPS-2026</div><img src='/images/papers/lrd.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Latent Refinement Decoding: Enhancing Diffusion Language Models by Refining Belief States](https://arxiv.org/abs/2510.11052) <br>
**Qinglin Zhu**, Yizhen Yao, Runcong Zhao, Yanzheng Xiang, Siya Qi, Amrutha Saseendran, Chen Jin, Philip Alexander Teare, Bin Liang, Yulan He, Lin Gui.
- Proposes Latent Refinement Decoding (LRD), a two-stage framework that tackles information loss and premature commitment in diffusion-based language models via latent refinement and predictive feedback.<br>
- Enables faster, globally consistent parallel generation as a principled alternative to autoregressive decoding.<br>
</div>
</div>

<div class='paper-box' id='paper-soft-reasoning'><div class='paper-box-image'><div><div class="badge">ICML-2025 Spotlight</div><img src='/images/papers/soft-reasoning.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Soft Reasoning: Navigating Solution Spaces in Large Language Models through Controlled Embedding Exploration](https://www.arxiv.org/abs/2505.24688) [![GitHub](https://img.shields.io/badge/GitHub--blue?logo=github&style=social)](https://github.com/alickzhu/Soft-Reasoning)  <br>
**Qinglin Zhu**, Runcong Zhao, Hanqi Yan, Yulan He, Yudong Chen, Lin Gui.

- Proposes an embedding-based search framework that guides LLM generation by optimising the first token's embedding.<br>
- Combines embedding perturbation for controlled exploration with Bayesian optimisation via a verifier-guided objective, balancing exploration and exploitation.
</div>
</div>

<div class='paper-box' id='paper-follow-latent-roadmap'><div class='paper-box-image'><div><div class="badge">EMNLP-2026 Oral</div><img src='/images/papers/follow-latent-roadmap.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Follow the Latent Roadmap: Navigating Revocable Decoding for Diffusion LLMs with Anchor Tokens](https://arxiv.org/abs/2606.16847) <br>
Yizhen Yao\*, **Qinglin Zhu**\*, Runcong Zhao, Xiangxiang Dai, Yanzheng Xiang, Yulan He, Lin Gui.
- Proposes ASRD, a training-free framework that decouples diffusion-LLM decoding context into trusted **Anchor Tokens** and uncertain candidates to curb error propagation.<br>
- Anchor-Guided Generation and Anchor-Perturbed Verification deliver up to +6.4% accuracy and 7.2× throughput on math and code benchmarks.
</div>
</div>

<div class='paper-box' id='paper-mirror'><div class='paper-box-image'><div><div class="badge">ACL-2024</div><img src='/images/papers/mirror.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Mirror: A Multiple-perspective Self-Reflection Method for Knowledge-rich Reasoning](https://arxiv.org/abs/2402.14963) <br>
Hanqi Yan\*, **Qinglin Zhu**\* , Xinyu Wang, Lin Gui, Yulan He. [![GitHub](https://img.shields.io/badge/GitHub--blue?logo=github&style=social)](https://github.com/hanqi-qi/Mirror)
- Proposes Mirror, enabling LLMs to reflect from multiple perspectives via Navigator–Reasoner cooperation.<br>
- Encourages both diverse and consistent reasoning to overcome self-reflection traps.<br>
</div>
</div>

- ``ICML-2026`` [Stop the Flip-Flop: Context-Preserving Verification for Fast Revocable Diffusion Decoding](https://arxiv.org/abs/2602.06161) <br>
  Yanzheng Xiang, Lan Wei, Yizhen Yao, **Qinglin Zhu**, Hanqi Yan, et al.
- ``ICML-2026`` [Linear Ensembles Wash Away Watermarks: On the Fragility of Distributional Perturbations in LLMs]() <br>
  Zhihao Wu, Gracia Gong, **Qinglin Zhu**, Yudong Chen, Runcong Zhao.
- ``ICML-2026`` [Detecting Contextual Hallucinations in LLMs with Frequency-Aware Attention](https://arxiv.org/abs/2602.18145) <br>
  Siya Qi, Yudong Chen, Runcong Zhao, **Qinglin Zhu**, Zhanghao Hu, et al.
- ``EMNLP-2025`` [Sparse Activation Editing for Reliable Instruction Following in Narratives](https://arxiv.org/abs/2505.16505) <br>
  Runcong Zhao, Chengyu Cao, **Qinglin Zhu**, et al.

## 🔍 Retrieval and Memory for LLMs

<div class='paper-box' id='paper-xmemory'><div class='paper-box-image'><div><div class="badge">NeurIPS-2026</div><img src='/images/papers/xmemory.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Beyond RAG for Agent Memory: Retrieval by Decoupling and Aggregation](https://arxiv.org/abs/2602.02007) <br>
Zhanghao Hu\*, **Qinglin Zhu**\*, Runcong Zhao, Di Liang, Hanqi Yan, Yulan He, Lin Gui.

- Proposes xMemory, which decouples agent memories into semantic components and organises them hierarchically.<br>
- Retrieves via top-down aggregation to capture diverse themes, outperforming standard RAG on long-horizon agent tasks.
</div>
</div>

<div class='paper-box' id='paper-xcompress'><div class='paper-box-image'><div><div class="badge">AAAI-2026 Oral</div><img src='/images/papers/sps-aaai.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Beyond Perplexity: Let the Reader Select Retrieval Summaries via Spectrum Projection Score](https://ojs.aaai.org/index.php/AAAI/article/view/40371) <br>
Zhanghao Hu, **Qinglin Zhu**, Siya Qi, Yulan He, Hanqi Yan, Lin Gui.
- Proposes SPS, a supervision-free metric to assess semantic alignment between retrieved summaries and LLM representations.<br>
- Introduces xCompress, an inference-time controller that ranks and compresses retrievals to improve generation and clarify retrieval–generation interaction.<br>
</div>
</div>

<div class='paper-box' id='paper-embqa'><div class='paper-box-image'><div><div class="badge">ACL-2025</div><img src='/images/papers/embqa.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Beyond Prompting: An Efficient Embedding Framework for Open-Domain Question Answering](https://arxiv.org/abs/2503.01606)  <br>
Zhanghao Hu, Hanqi Yan, <b>Qinglin Zhu†</b>, Zhenyi Shen, Yulan He, Lin Gui.
- Proposes EmbQA, an embedding-level framework for open-domain QA that optimizes retrieval with unsupervised contrastive
  learning and improves answer diversity via exploratory embeddings.<br>
</div>
</div>

- ``IEEE TASLP`` [Meta-Memory for Large Language Models]() <br>
  Bin Liang, Chenxin Ke, Runcong Zhao, **Qinglin Zhu**, Lin Gui, Yulan Yu, Heng Wang, Ruifeng Xu, Kam-Fai Wong.
- ``EACL Findings`` [Beyond Static Cropping: Layer-Adaptive Visual Localization and Decoding Enhancement](https://arxiv.org/abs/2602.04304) <br>
  Zipeng Zhu, Zhanghao Hu, **Qinglin Zhu**, et al.

## 📚 Narrative Understanding

<div class='paper-box' id='paper-symbolic-thought'><div class='paper-box-image'><div><div class="badge">ACL-2026 Demo</div><img src='/images/papers/symbolic-thought.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[SymbolicThought: Integrating Language Models and Symbolic Reasoning for Consistent and Interpretable Human Relationship Understanding](https://arxiv.org/abs/2507.04189) <br>
Runcong Zhao, **Qinglin Zhu**\*, Hainiu Xu, Bin Liang, Yulan He, Lin Gui.

- Proposes SymbolicThought, a human-in-the-loop system combining LLM extraction and symbolic reasoning for character relationship understanding.
- Supports editable relationship graphs, logical constraints, and interactive conflict resolution.
</div>
</div>

<div class='paper-box' id='paper-conan'><div class='paper-box-image'><div class="badge">ACL-2024 Findings</div><div><img src='/images/papers/conan.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[Large Language Models Fall Short: Understanding Complex Relationships in Detective Narratives](https://arxiv.org/abs/2402.11051)<br>
Runcong Zhao\*, **Qinglin Zhu**\* , Hainiu Xu, Jiazheng Li, Yuxiang Zhou, Yulan He, Lin Gui. [![GitHub](https://img.shields.io/badge/GitHub--blue?logo=github&style=social)](https://github.com/BLPXSPG/Conan/tree/main)

- Existing datasets for narrative understanding often fail to represent the complexity and uncertainty of relationships in real-life social scenarios.
- To address this gap, we introduce a new benchmark, Conan, designed for extracting and analysing intricate character relation graphs from detective narratives.
</div>
</div>

<div class='paper-box' id='paper-player'><div class='paper-box-image'><div><div class="badge">Preprint</div><img src='/images/papers/player.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

[PLAYER*: Enhancing LLM-based Multi-Agent Communication and Interaction in Murder Mystery Games](https://arxiv.org/abs/2404.17662) <br>
**Qinglin Zhu**, Runcong Zhao, Jinhua Du, Lin Gui, Yulan He. [![](https://img.shields.io/github/stars/alickzhu/PLAYER?style=social)](https://github.com/alickzhu/PLAYER)

- We propose PLAYER*, a novel framework for Murder Mystery Games (剧本杀) using an anytime sampling-based planner and a questioning-driven search framework.
</div>
</div>

## 😆 Sentiment Analysis and Stance Detection

- ``ACL-2022`` [JointCL: A Joint Contrastive Learning Framework for Zero-Shot Stance Detection](https://aclanthology.org/2022.acl-long.7/) <br>
  Bin Liang\*, **Qinglin Zhu**\* , Xiang Li, Min Yang, Lin Gui, Yulan He, and Ruifeng Xu. [![GitHub](https://img.shields.io/badge/GitHub--blue?logo=github&style=social)](https://github.com/HITSZ-HLT/JointCL) <br>
- ``SIGIR-2022`` [Enhancing Zero-Shot Stance Detection via Targeted Background Knowledge](https://dl.acm.org/doi/10.1145/3477495.3531807) <br>
  **Qinglin Zhu**, Bin Liang, Jingyi Sun, Jiachen Du, Lanjun Zhou, and Ruifeng Xu.
- ``CCL-2020`` [Attention-based Recurrent Network Combined with Financial Lexicon for Aspect-level Sentiment Classification](https://aclanthology.org/2020.ccl-1.63/) <br>
  **Qinglin Zhu**, Bin Liang, Liuyu Han, Yi Chen, Ruifeng Xu, and Ruibin Mao.
- ``LREC-2020`` [Target-based sentiment annotation in Chinese financial news](https://aclanthology.org/2020.lrec-1.620/#:~:text=The%20clause%20reflecting%20the%20profitability,expression%20for%20determining%20the%20polarity.) <br>
  Chaofa Yuan, Yuhan Liu, Rongdi Yin, Jun Zhang, **Qinglin Zhu**, Ruibin Mao, Ruifeng Xu.

## 🗣️ Argumentation Mining and Sequence Labeling

- ``ACL-2022`` [Have my arguments been replied to? Argument Pair Extraction as Machine Reading Comprehension](https://aclanthology.org/2022.acl-short.4/) <br>
  Jianzhu Bao, Jingyi Sun, **Qinglin Zhu**, and Ruifeng Xu.
- ``SemEval-2021`` [HITSZ-HLT at SemEval-2021 Task 5: Ensemble Sequence Labeling and Span Boundary Detection for Toxic Span Detection](https://aclanthology.org/2021.semeval-1.63/) <br>
  **Qinglin Zhu**, Zijie Lin, Yice Zhang, Jingyi Sun, Xiang Li, Qihui Lin, Yixue Dang, and Ruifeng Xu.
- ``NLPCC-2021`` [A Hierarchical Sequence Labeling Model for Argument Pair Extraction](https://link.springer.com/chapter/10.1007/978-3-030-88483-3_38) <br>
  Jingyi Sun, **Qinglin Zhu**, Jianzhu Bao, Jipeng Wu, Caihua Yang, Rui Wang, and Ruifeng Xu.
