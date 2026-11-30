# FOFA 自然语言查询转换

本仓库把参赛包 `pkg-08e82c8d` 的 100 道自然语言资产搜索题，转换成可提交的 `答案.json`。

技术选择是 Python 3 标准库加 pytest。转换过程是确定性的查询构造，不引入 Web 框架、数据库或在线推理依赖。运行时不需要第三方包；测试需要 pytest。

## 布局

| 路径 | 作用 |
| --- | --- |
| `src/fofa_nl2query/foundation` | 引号转义、与或优先级、端口和地址合法性、证书序列号、图标哈希 |
| `src/fofa_nl2query/core` | 直接字段映射与布尔组合 |
| `src/fofa_nl2query/boundary` | 不能转换、矛盾条件、形态、翻译纠错、外部取证 |
| `src/fofa_nl2query/wrapup` | 组装并校验答卷 |
| `exam/` | 题目与已确认的需求分析，不覆盖本 README |
| `答案.json` | 提交用答卷。`选手名称` 为 `何明鑫` |
| `docs/DECISIONS.md` | 关键判断与出处 |
| `docs/DELIVERY.md` | 交付报告 |

各层模块文档写明了验收标准和对应测试。

## 验证

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest -q
PYTHONPATH=src python3 -m fofa_nl2query.wrapup.build
```

`python3 -m pytest` 能直接收集测试，是因为 `pyproject.toml` 把 `src` 加进了 Python 路径。重新生成答卷需要 `PYTHONPATH=src`。生成结果必须与测试里的构造结果一致。
