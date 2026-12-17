# 项目计划（2026-12-16 开始，约两周，每天一小步）

## 第1阶段 骨架（第1-3天）
- [ ] GitHub repo
- [ ] 语料：公开保险条款/员工手册模板 PDF
- [ ] LLM API key
- [ ] 文档摄入+切分、向量检索、带引用回答

## 第2阶段 FDE味（第4-8天）
- [ ] 权限隔离（员工/HR）
- [ ] 拒答机制
- [ ] Hybrid search + rerank

## 第3阶段 Evals（第9-11天）
- [ ] 50题 golden dataset
- [ ] 准确率/引用/拒答指标，失败分析，before/after

## 第4阶段 部署+handover（第12-14天）
- [ ] AWS 部署、demo 链接、成本/延迟
- [ ] README + runbook
- [ ] 填 FDE 简历 Project Experience 四条

## 进度 2026-12-16 晚
- [x] GitHub repo: github.com/Carina920/policy-rag-assistant
- [x] 语料：员工手册55政策（占位符已填具体值）+ HR内部文档4节
- [x] 摄入切分 121 chunks，BM25检索，角色权限过滤
- [x] Gemini生成（gemini-3.5-flash-lite，免费额度），引用+拒答实测4/4
- [x] Eval集20题，检索+权限 20/20
- [x] Hybrid检索（BM25+TF-IDF，RRF融合），eval仍20/20
- [x] FastAPI服务（/health、/ask，角色参数）+ 单页前端，本地实测通过
- [x] 语料数字校正（产假100%工资、hybrid 3天/周、病假累积、notice 2周等7处）
- [ ] AWS部署、runbook、eval扩到50题
- [x] FastAPI服务 /ask /health + 前端页面，延迟约1-1.6s
- [x] Runbook + Dockerfile + 本地 git commit（待 push 到 GitHub）
- [x] 代码已推到 GitHub（16个文件，2026-12-16晚）
