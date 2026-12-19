<p align="center">
  <img src="./assets/hero-kolcy.svg" alt="kolcy — Java 后端 / RAG / AI Agents" width="100%" />
</p>

> 我的工程习惯：先测量，再修改，用可复现的测试固定结论。  
> 我在南京审计大学金审学院读计算机科学与技术（2028 届），方向是 Java 后端。

## 01 / 精选项目

### [rag-kit](https://github.com/kolcy/rag-kit) — 本地 RAG 引擎
`Java 17` `Spring Boot 3.5` `MySQL 8` `Ollama`

不依赖云端 API 的检索增强问答最小实现：文档切块 → bge-m3 向量化 → 余弦 Top-K → 双提示词编排 → 本地模型作答。检索阈值 **0.55** 由实测相似度分布标定；命中与未命中都调用模型，只切换 system prompt；**37 条离线测试**不依赖 MySQL 与 Ollama 即可运行。软件著作权 `2025SR2541132`（共同著作权人）。

[查看项目 →](https://github.com/kolcy/rag-kit)　·　[设计决策 →](https://github.com/kolcy/rag-kit#设计决策)

### [Celeste AI](https://github.com/kolcy/celeste-ai) — 逐帧游戏 AI 环境
`Python` `C#` `Everest` `Reinforcement Learning`

目标：让 AI 从零学会玩《蔚蓝》。不是录屏脚本，而是真正的逐帧控制：Python 决定游戏时间，没有指令时游戏完全冻结。通过 TCP 注入输入、冻结 / 单步，把单个房间变成可复现的实验环境——同一串 **135 帧**动作连跑三次，轨迹 MD5 完全一致。

[查看项目 →](https://github.com/kolcy/celeste-ai)

## 02 / 技术栈

**后端**　`Java` `Spring Boot` `Spring Security` `MyBatis` `JPA`  
**数据**　`MySQL` `Redis`  
**AI**　`RAG` `Ollama` `bge-m3` `Embedding`  
**工具**　`Git` `Maven` `Linux` `Python` `C#`

## 03 / 联系

正在寻找 Java 后端实习机会。现居南京，可立即到岗；学期内每周 4 天，假期全职。

[2312118085@qq.com](mailto:2312118085@qq.com)　·　[GitHub](https://github.com/kolcy)
