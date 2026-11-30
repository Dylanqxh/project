# 交付报告

## 做了什么

仓库原先只有一行 README。现在补上了一套 Python 3 转换程序、四层测试、100 题答卷和决策记录。

- `src/fofa_nl2query/foundation`：FOFA 字面量转义、与或括号、端口和地址校验、证书序列号十进制、图标哈希。
- `src/fofa_nl2query/core`：73 道直接映射题。
- `src/fofa_nl2query/boundary`：27 道边界题，包括不能转换、M015、M093、形态、翻译纠错和 M096–M100。
- `src/fofa_nl2query/wrapup`：按 `exam/questions.json` 的题号顺序生成答卷。
- `答案.json`：UTF-8 JSON 对象，参赛包编号 `pkg-08e82c8d`，100 个题号与题目文件一致，`选手名称` 为 `何明鑫`。
- `exam/`：题目、已确认的需求分析和 octodex 图标副本。没有改写仓库以外的参赛原文，也没有覆盖成另一份 README。
- `docs/DECISIONS.md`：字段、外部证据和纠错题的取值依据。

运行时只使用 Python 标准库。测试依赖 pytest。没有 Web 框架，也没有把账号或密钥写进仓库。

## 如何验证

在仓库根目录执行：

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest -q
PYTHONPATH=src python3 -m fofa_nl2query.wrapup.build
```

第一条安装 pytest。第二条跑全部测试。第三条按当前代码重写 `答案.json`；重写后的文件必须仍通过测试，因为测试会比较磁盘文件和构造结果。

## 实际执行的命令和结果

环境：Python 3，pytest 9.2.0。工作目录为仓库根目录。

```text
$ python3 -m pytest -q
..................                                                       [100%]
18 passed in 0.03s
```

```text
$ PYTHONPATH=src python3 -m fofa_nl2query.wrapup.build
/workspace/答案.json
```

答卷核对：无 BOM，100 条答案，`选手名称` 为 `何明鑫`。参赛包编号仍是 `pkg-08e82c8d`，查询语句没有因填写姓名而改动。

18 个测试分布为：foundation 8、core 3、boundary 3、wrap-up 2。foundation 先于 core，core 先于 boundary，boundary 先于 wrap-up。

## 剩余风险

这些查询没有在 FOFA 线上执行。仓库里不能放 API 密钥，本环境也没有可用的 FOFA 账号。语法和外部事实是按公开文档核对的，但下面几项如果线上存储形式不同，命中集会变：

- 江原道地区名使用 `Gangwon`。FOFA 若只存 `Gangwon-do` 或其他罗马字，M007 会偏少；`Gangwon` 作为包含匹配可以命中更长的 `Gangwon-do`。
- 华为云使用整理得到的 `cloud_name="HuaWeiCloud"`。若线上值是另一种大小写，M011 会漏。
- `category="邮件系统"`、`app="Grafana"`、`app="WordPress"`、`app="HIKVISION-视频监控"`、`app="HFS"` 使用的是公开规则名。规则改名后对应题目会空。
- `tls.version` 使用带空格的 `TLS 1.0` / `TLS 1.3`。若索引值是 `TLS1.3` 或 `TLSv1.3`，M043 和 M069 会空。
- M082 的时间窗使用 `cert.not_after.after` 和 `cert.not_after.before`。这是证书时间字段配 FOFA `after` / `before` 的写法；如果评测环境不接受这种字段名，该题会执行失败。
- M097 的哈希来自页面声明的 `/favicon.ico`。如果 FOFA 抓的是另一张图标，哈希会对不上。
- M098 现场 TLS 超时，标题和域名特征来自 2026-08-20 的公开记录。仿冒站若已经换域名但保留页面，这条查询不会跟上。
- M099 把应用规则和 `Apache/2.4.49` 的多种出现位置做了并集。只标了产品、版本字符串却不是 `2.4.49` 的资产不会进入结果。

## 选手名称

`选手名称` 已按用户提供的字符串写成 `何明鑫`。重建答卷时 `wrapup.build.CONTESTANT_NAME` 会写入同一个值。
