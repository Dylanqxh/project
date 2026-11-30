# 决策记录

规则来源是 `exam/requirements-analysis.md`，以及下面核对过的现行资料。评分看执行结果，因此字段名按 FOFA 官方语法填写，不按“意思相近”替换。

已确认并且已经落实：

- M015 写成 `protocol="socks5"`，不使用不能转换固定句。
- M093 写成 `country="US" && country!="US"`。这是合法查询，执行结果为空。
- `选手名称` 为 `何明鑫`，与用户随后提供的字符串一致，前后没有空格或标点。

不能转换且必须一字不差使用固定句的题目只有：

- M091，端口 `1000000` 超出 0–65535。
- M092，`1.2.3.4.5` 不是合法 IPv4 或 CIDR。
- M094，“最安全的网站”是主观评价。
- M095，题干写明没有容器监控数据或运行时权限。

## 语法约定

依据 FOFA 查询语法与 [fofa.info/api](https://fofa.info/api) 字段表，以及 FofaInfo/GoFOFA 的字段注释：

- `=` 为包含匹配，`==` 为完全匹配，`!=` 为不匹配，`*=` 用 `*` / `?` 做通配。
- `field==""` 表示字段存在且为空；`field!=""` 表示值不为空。较完整的语法转载把 `!=""` 解释成“值不为空”，与“不匹配空串”一致。
- 网站类资产使用 `type="subdomain"`。是否绑定域名使用 `is_domain`。
- `cert.is_match` 表示证书与域名是否匹配。`cert.is_equal` 表示颁发者与持有者是否相同。`cert.is_valid` 表示 FOFA 标记的证书可信，`cert.is_expired` 表示是否过期。中文 API 页对 `is_match` / `is_equal` 的说明与英文页和 GoFOFA 注释相反，实现采用后者。
- 中国大陆排除港澳台使用 FOFA 自己的教程写法：`country="CN" && region!="HK" && region!="TW" && region!="MO"`。只写“中国”的 M014、M075 不加这三项。
- 英国使用 ISO 代码 `GB`。德国地区使用 FOFA 结果页实际展示的 `Bayern` / `Munich`。韩国江原道使用地区名主干 `Gangwon`。
- 云厂商取值来自针对 FOFA `cloud_name` 的整理：亚马逊为 `Amazon`，华为云为 `HuaWeiCloud`。是否使用云服务使用 `is_cloud`。
- 证书序列号在 FOFA 的 `cert.sn` 中是十进制整数（gofofa 的 stats 输出即为十进制）。带冒号的十六进制先去掉冒号再转十进制。

## 外部取证

### M096 Jenkins

来源：<https://www.jenkins.io/doc/book/security/services/> 的 TCP Agent Listener Port。示例诊断响应里的字段是：

`Jenkins-Agent-Protocols`、`Jenkins-Version`、`Jenkins-Session`、`Client`、`Server`、`Remoting-Minimum-Version`。

产品名是 Jenkins。以产品名或 `Remoting` 开头的是前三个加上 `Remoting-Minimum-Version`。`Client` 和 `Server` 不进入查询。正文或响应原文任一命中即可，对应 `body` 与 `banner`。不写端口，也不保留示例里的版本 `2.289` 和会话 `b4783dfa`。

### M097 图标

`https://octodex.github.com/` 的 HTML 只声明了 `/favicon.ico`。下载该图标（6518 字节，SHA-256 `20c67acbdf77f66d5f959a91818950c8873455151a123ea36641ccfda7a52cc3`），按 FOFA 的算法计算：标准 Base64（每 76 字符换行）再做有符号 MurmurHash3-32。结果是 `-1493334710`。查询排除源主机，对应题干里的“其他资产”。图标副本在 `exam/fixtures/octodex-favicon.ico`，测试会重算哈希。

### M098 仿冒特征

现场访问 `msp.gov.cn.poliec.com` 时 TCP 443 能连通，但 TLS 握手超时，页面和证书没有现场取到。特征采用 2026-08-20 对该主机的公开记录（独眼情报，转载于 CN-SEC）：

- 可注册域是 `poliec.com`，由 `police` 换位得到。
- 子域把 `msp.gov.cn` 嫁接在前面，用来模仿公安部域名 `mps.gov.cn`。
- 同证书姐妹域是 `www.gov.hk.poliec.com`。
- 页面标题是“中华人民共和国公安部”。
- 同 IP 上还有无关站点，因此不用 IP 作为特征。

查询是 `domain=="poliec.com" && title="中华人民共和国公安部"`。它同时覆盖上述两个主机，并避开同 IP 的无关站点。

### M099 CVE-2021-41773

CVE.org 记录（CNA：Apache Software Foundation）写明该漏洞只影响 Apache HTTP Server 2.4.49。FOFA 侧对该产品使用的应用规则是 `app="APACHE-Web-Server"`（FOFA 数据通报中的查询）。版本同时用 `product.version`、`server`、`banner` 和 `header` 表达 `2.4.49`，避免产品版本字段未回填时漏掉 `Apache/2.4.49`。查询里不出现 CVE 编号。

### M100 证书

颁发者通用名称按原文字完全匹配：`cert.issuer.cn=="ZeroSSL ECC DV SSL CA 2"`。序列号 `63:BD:83:71:62:14:83:6E:F8:00:75:35:61:61:EB:06` 转为十进制 `132577581667764526475870473477991557894`，写入 `cert.sn=="..."`。

## 翻译、纠错和材料

- M083：Shodan 的 `"Server: nginx"` 与 `http.title:"Welcome"` 落到响应头和标题。
- M084：`intitle` / `intext` 落到 `title` 与 `body`。
- M085：HTML 的 login 用 `body`，域名包含用 `host`。
- M086：Hunter 的 `domain.suffix!="google.com"` 落到根域 `domain!="google.com"`，空标题用 `title==""`。
- M087：Censys 的两条 header 条件保持为或关系。
- M088：去掉弯引号。香港同时覆盖 `country="HK"` 与教程中的 `region="HK"`。`server` 保持完全匹配，ASN 4134 排除。
- M089：80 端口全部保留；8080 仅在状态码 200 时保留。`&&` 用括号包住，避免和 `||` 绑错。
- M090：`Etag` 与 `Content-Length` 保留材料中的值，其余响应头只要求字段名。不加入状态码。
- M032：`200 OK` 按题干要求留在 `banner`，不写成 `status_code`。
- M023、M076 的“恰好 N 个字符”使用 `*=` 的 `?`。M079 把主机地址收成 `/16`。M080 用五个主机地址的闭区间，不写成更大的 CIDR。
- M081 用四项指纹的全部两两组合，覆盖“至少两项有值”。
- M082 的过期时间使用 `cert.not_after.after` / `cert.not_after.before`，时间字符串保留题干到秒。证书条件是 FOFA 标记的匹配且有效：`cert.is_match=true && cert.is_valid=true`。
