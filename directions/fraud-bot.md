## Fraud 与 Bot 行业：产业链与对抗（深度版 · 2026-12-17）

> 系列：Safety & Security Trends · 线三深度版，基于 [v2 总览](https://liugongxun5-collab.github.io/safety-security-trends-2026/) 第 4 节展开。
> 证据标注：**[事实]** 一手来源或多家可信来源一致 · **[待核]** 只有二手、厂商或社区来源 · **[推测]** 本报告的判断。厂商数据只说明趋势方向。方括号数字对应文末来源。本报告只用公开信息，不包含任何非公开或内部信息。

### 0. 一段话结论

2025–2026 年，fraud 与 bot 行业有三个结构性变化。**第一，诈骗变成一个有上下游的产业。** 东南亚强迫劳动园区负责“生产”，Telegram 担保市场和稳定币负责“清算”，代理 IP、SIM 和账号农场负责“分发”。美国 2025 年报告的网络犯罪损失约 209 亿美元，加密投资诈骗约 72 亿美元，是损失最大的一类 [1][2]。**第二，执法从抓人转向打基础设施。** 2025-10 太子集团一案中，美方提起史上最大的民事没收（127,271 BTC，起诉时约 150 亿美元）；2026 年制裁对象扩展到给园区拉网线的老挝电信商和看守园区的安保公司 [5][6][7]。**第三，自动化流量的主体从脚本变成 AI agent。** 厂商数据显示，打到登录页的 AI bot 请求在 2026 年上半年涨了约 8 倍，但能暂停可疑 agent 的企业只有约 12% [10][11]。对 Roblox 这样的 UGC 平台，风险最集中的位置**已经从玩家账号移到了开发者账号、平台指标和账号转售市场**。治理的抓手是三件事：会话绑定与关键操作再认证、按账号可信度给指标打折、agent 身份与权限管理 [推测]。

### 1. 现状与威胁

#### 1.1 规模：损失在涨，统计只看到一部分

| 指标 | 数值 | 来源 / 标注 |
|---|---|---|
| FBI IC3 2025 年网络犯罪报告损失 | 约 208.8 亿美元，100.9 万件投诉（2024 年为 166 亿） | [1] **[事实]**（多家媒体转述 IC3 报告，数字一致） |
| 其中加密投资诈骗 | 约 72 亿美元，单项最大 | [1] **[事实]** |
| IC3 首次单列“AI 相关”投诉 | 22,364 件，调整后损失 8.93 亿美元 | [1] **[待核]**（二手转述） |
| FTC 2025 年消费者报告欺诈损失 | 约 159 亿美元，历史新高；冒充类 35 亿；投资类 79 亿 | [2] **[事实]** |
| Chainalysis：2025 年加密诈骗收入 | 链上可追踪部分至少 140 亿美元，估计超过 170 亿；冒充类事件同比约 +1,400% | [3] **[待核]**（厂商报告，经二手转述） |
| UNODC 2026-07 评估：东亚和东南亚诈骗造成的 2025 年损失 | 883 亿至 1,141 亿美元；园区里发现来自至少 80 个国家的人员 | [4] **[待核]**（AP 和 Decrypt 转述，未直接读到原文） |

**[推测]** 以上统计口径不同，不能相加。但方向一致：损失在涨，而且报告到官方的只是一小部分（FTC 自己估计 2024 年的真实欺诈成本可能接近 1,959 亿美元 [2]）。

#### 1.2 产业链：五个环节

```
获客/触达            信任建立            收割                  清算/洗钱                 基础设施
社媒/广告/游戏内 →   杀猪盘话术、冒充、 →  假投资平台、ATO、 →   稳定币 + Telegram 担保 →  代理IP/住宅代理、SIM农场、
私信、钓鱼页        深度伪造音视频       账号与虚拟物品转卖     市场、地下钱庄            账号农场、园区网络与安保
```

- **生产端：强迫劳动园区。** 美财政部 2026-12-15 披露，老挝电信商 Laos Mobile 从泰国一侧拉网线，接入缅甸 Tai Chang 1.0 园区，并提供代理服务，让园区里的人**以美国 IP 注册美国社交媒体账号**，再去诈骗美国人。柬埔寨的安保公司负责看守园区，防止被贩运的人逃跑 [6] **[事实]**。对平台而言，这条记录说明“IP 地理位置”这一信号已经被系统性伪造 **[推测]**。
- **清算端：担保市场。** Telegram 于 2025-05 封禁了 Huione Guarantee 和 Xinbi Guarantee；FinCEN 于 2025-10 对 Huione 集团发布 311 条款最终规则，把它切出美元体系 [5][8]。此后交易量先流向 Tudou 担保，Tudou 据报 2026-01 停止运营，Xinbi 又回到 Telegram，日流入量大涨 [8] **[待核]**。**[推测]** 这类市场打掉一个就冒出下一个，执法可以抬高成本，但很难让它们消失。
- **分发端：代理、SIM 和账号。** 美国特勤局 2025-09 在纽约周边查获 300 多台 SIM 服务器和约 10 万张 SIM 卡 [12] **[事实]**。官方定性是威胁通信和匿名通信，**公开材料没有说它被用于批量注册账号**，本报告不做这个推断。

#### 1.3 Bot 与 AI agent：从脚本到“会说话的自动化”

- **[待核]** DataDome《State of Bot & Agent Security Report 2026》（2026-09-22，统计期 2025-07 至 2026-06）[10]：
  - 恶意 bot 流量增长约 124%，是人类流量增速（13.2%）的 9 倍多；
  - 打到登录页的 AI bot 月请求量从 2026-01 的 1,190 万涨到 06 的 9,970 万，约 8.4 倍，与 v2 写的“8×+”一致；
  - 2026 上半年，agent 打到登录、表单、购物车、支付、注册页的请求共 6.056 亿次，其中登录页占 51.7%；
  - 2026-02 到 07，伪装成 AI agent 的流量增长 45%；
  - 抽测热门网站，65.3% 一类 bot 都拦不住，能拦住全部 10 类的只有 2.4%。注意测试方法比往年有调整，不宜跨年比较。
- **[待核]** Sumsub《Identity Fraud Report 2026》[11]（已核对厂商原页面）：
  - 全球身份欺诈率连续两年下降：2024 年 2.6%，2025 年 2.2%，2026 年 1.6%；
  - 但攻击更复杂了：数字篡改证件占确认欺诈的 17%（2024 年为 5%），深度伪造同比 +31%；
  - 53% 的企业发现或怀疑过与 AI agent 有关的欺诈。只有 37% 的企业核验是谁授权了某个 agent，只有 12% 能暂停 agent。遭遇过 agent 欺诈的企业里，49% 碰到的是正规 agent 被恶意指令操纵。
- **[事实]** 深度伪造攻击 KYC 的标准链条已经成形：伪造证件、换脸，再用虚拟摄像头注入视频流。WEF 2026 报告从地下论坛收集到 17 款换脸工具和 8 款摄像头注入工具，并把“可规模化的注入攻击”列为未来 12–15 个月的主要趋势之一 [13]。

**[推测]** 一个要点是：**欺诈“率”在下降，欺诈“质量”在上升**。粗糙的量产攻击被拦下了，剩下的是多步骤、跨账号、用 AI 拼装的攻击。依赖单点规则（单次活体检测、单个 IP 信誉）的防线，失效会越来越快。

### 2. 关键玩家与技术

#### 2.1 防守方格局（按能力分层）

| 层 | 代表玩家 | 能力 / 2026 动向 | 标注 |
|---|---|---|---|
| Bot 管理 / WAF | Cloudflare、Akamai、DataDome、HUMAN、Kasada、F5 | 设备与行为指纹、挑战；开始区分“已签名的 agent”和“伪装的 agent” | 名单为行业概览 |
| 风控与账号防护 | Arkose Labs（有 Roblox 案例）[22]、Sift、SEON、Sardine、Fingerprint | 注册/登录风险评分、挑战、关联图谱 | **[事实]** Arkose 公开了 Roblox 案例 |
| 身份 / KYC / 活体 | Sumsub、Persona、Incode、iProov、Jumio、Entrust/Onfido | 注入攻击检测（CEN TS 18099 测试）、可复用凭证 | [13] |
| 链上情报 | Chainalysis、TRM Labs、Elliptic | 园区资金溯源，支撑没收与制裁 | [3][5] |
| Agent 身份标准 | Cloudflare Web Bot Auth、Visa Trusted Agent Protocol、Mastercard Agent Pay | 用 HTTP Message Signatures 给 agent 签名，区分“浏览”和“支付”意图 | [14] **[事实]**（2025-10 发布，2026 年的采用率 **[待核]**） |

#### 2.2 技术对抗的五个焦点

1. **会话劫持取代密码破解。** 窃密木马偷的是已登录的会话 token，可以绕过 2FA 和 passkey [17] **[事实]**。防御方向是设备绑定会话（DBSC、token binding）和关键操作再认证 **[推测]**。
2. **Agent 身份。** 从“猜它是不是 bot”转向“验证它是谁的 agent、被授权做什么” [14] **[事实]**。灰色地带在于，伪装成正规 agent 本身就是一种新攻击 [10]。
3. **注入攻击与活体检测。** 虚拟摄像头和仿真器注入正在规模化，单次活体检测不再够用，需要检测采集链路的完整性 [13]。
4. **IP 与地理信号失效。** 园区借助住宅代理获得美国 IP [6] **[事实]**，所以单靠 IP 的风控价值在下降 **[推测]**。
5. **图谱与群体检测。** 账号农场、刷量和洗钱网络都是“群体”行为，单账号模型看不出来。Roblox 公开表示在用 AI 模型识别异常行为及其关联的小号（alt）[18] **[事实]**。

### 3. 法规与执法动态

| 辖区 | 动作 | 对平台意味着什么 | 标注 |
|---|---|---|---|
| 美国 · 行政令 | E.O. 14390（2026-03-06）《打击针对美国公民的网络犯罪、欺诈与掠夺性计划》，要求全政府协同打击海外诈骗网络 | 制裁、没收、起诉的节奏会持续加快 | [6] **[事实]** |
| 美国 · DOJ Scam Center Strike Force | 2025-11 成立；2026-04-23 起诉缅甸 Shunda 园区的两名经营者，限制超过 7 亿美元加密资产，查封招募用的 Telegram 频道和 503 个假投资网站 | 平台上的账号、频道、域名都会成为执法对象和取证来源 | [7] **[事实]** |
| 美国 · OFAC | 2025-10 对太子集团 146 个目标实施美英联合制裁；2026-06-23 追加 9 人 26 实体；2026-12-15 制裁 Laos Mobile 及 5 家柬埔寨安保公司 | 制裁名单开始覆盖“基础设施提供方” | [5][6][9] **[事实]** |
| 美国 · FinCEN | 对 Huione 的 311 条款最终规则（2025-10）；2026-06 提议修订 | 担保市场和支付通道被切断 | [5][9] **[事实]** |
| 欧盟 · PSR/PSD3 | 平台接到欺诈内容通知后**未下架**，要对已经赔付消费者的支付机构承担责任；超大平台投放金融广告前须核验广告主资质 | 平台第一次可能在欺诈损失上承担金钱责任 | [15] **[待核]**（以律所解读为准，终稿和生效日期待查） |
| 英国 · Ofcom | 《在线安全法》欺诈广告行为准则草案（2026-07-10 至 10-02 征求意见），适用于 Category 1 和 2A 服务，约 40 项措施；最终声明最迟 2027 年中发布 | 大平台需要有广告库、账号完整性和申诉机制 | [16] **[事实]** |
| 澳大利亚 · 诈骗防范框架（SPF） | 2026 年指定银行、电信、数字平台三个行业；规则于 2026-08-31 生效；全面生效约在 2027-03-31 | 数字平台要承担预防、检测、报告、处置和赔付义务 | [19] **[待核]**（具体覆盖哪些服务类型待查） |

**[推测]** 监管思路的变化是：**从“诈骗是用户和骗子之间的事”转向“平台、电信、支付共同承担责任”**。欧盟 PSR 和澳大利亚 SPF 都把平台列为赔付链的一环。英国和欧盟的广告侧义务，则把“验证广告主”变成了默认要求。路透社 2025-11 报道，Meta 内部文件预估约 10%（约 160 亿美元）的年收入来自诈骗和违禁品广告，Meta 称这个估算“粗糙且过度宽泛”[20]。这类报道还在推动这股监管趋势。

### 4. 具体案例

#### 4.1 太子集团（Prince Group）：v2 待核项“查扣金额”的核验结果

- **[事实]** 2025-10-14，美国纽约东区联邦法院公开起诉书，指控太子集团创始人陈志犯电信欺诈共谋和洗钱共谋。同日，美方对 **约 127,271 BTC** 提起民事没收，起诉时价值约 150 亿美元，DOJ 称这是其历史上最大的没收行动 [5][9]。
- **[事实]** 这批币存放在 25 个非托管钱包里。TRM 认为它与 2020-12 所谓的 LuBian 矿池“被盗”事件有关，指出那次事件可能是内部转移而非外部入侵 [5]。
- **[事实]** 2026-01-07，柬埔寨宣布逮捕陈志，并应中方请求将他引渡到中国 [21]。（注：有一份 2026-07 的二手资料仍写他“在逃”，与主流报道冲突，以主流报道为准。）
- **[待核]** 没收**尚未有最终判决**。据律所解读，法院认定无法把自己的资金追踪到涉案钱包的受害者，不能以所有人身份对没收提出异议，但政府胜诉后受害者可以申请返还（remission）[9b]。
- **核验结论：** “查扣金额”应写成“**约 127,271 BTC（民事没收程序中，按 2025-10 起诉时价格约 150 亿美元，美元价值随币价波动）**”。不宜写成“已没收 150 亿美元”。

#### 4.2 园区基础设施打击：Laos Mobile（2026-12-15）

- **[事实]** 这是首次以“为园区提供网络和代理”为由制裁一家电信运营商 [6]。v2 写的“2026-12-16”应更正为 **2026-12-15**（以财政部新闻稿日期为准）。
- **[推测]** 启示：今后平台看到的“美国用户”，有相当一部分可能来自园区里的代理出口。注册风控需要识别住宅代理和数据中心代理，也需要做设备与行为的一致性校验。

#### 4.3 Roblox 生态：资产、账号、开发者

| 案例 | 时间 | 手法 | 标注 |
|---|---|---|---|
| 乌克兰警方抓获盗号团伙，涉及 61 万个 Roblox 账号 | 2025-10 至 2026-01 作案，2026-04 抓获 | 把窃密木马伪装成“游戏增强/免费奖励”工具散播；按账号里的限量物品和 Robux 余额给账号分级定价，在俄罗斯域名网站和封闭社群出售，获利约 22.7 万美元 | [17b] **[事实]** |
| 开发者整个游戏被盗 | 2026-04 至 06 | 在 Discord 上以“项目经理”招聘为诱饵，让开发者安装名为 `robase` 的 Python“数据库工具”（实为窃密木马）；偷走会话后修改 2FA 和 passkey，夺走 group、游戏和 Robux；有开发者自述 30 多天未能通过客服追回，媒体介入后才有进展 | [17] **[事实]**（Malwarebytes 转述 404 Media） |
| PyPI 恶意包 `roboat-utils`（MAL-2026-2512） | 2026-04-08 | 克隆正规的 Roblox API 封装库，新版本与恶意依赖同时发布，随后迅速删除；属于 “2026-03-rowrap” 系列行动 | [23] **[事实]** |
| 已验证年龄账号在 eBay 转售 | 2026-01 | 面部年龄检查上线几天后，“已验证”账号就以约 3–8 美元挂牌；Roblox 表示会要求重新验证，并测试“持续年龄检查” | [24] **[事实]**（多家媒体报道一致；v2 写的“约 5 美元”在这个区间内，可以保留） |
| 平台指标被刷 | 2026 | 社区反映关注数、收藏数、group 成员数、商品数据被刷，把玩家引向低质或诈骗游戏；bot 转向小游戏以规避新上线的检测 | [25] **[待核]**（社区帖，非官方） |
| 钓鱼规模 | 2026-07 | NordVPN 称 Roblox 是被冒充第二多的品牌（占 12.32%），一周内监测到 196 个 Roblox 钓鱼地址；钓鱼页还会索要 2FA 码、备用码和 PIN | [26] **[待核]**（厂商数据经二手转述） |
| 平台侧反制 | 2025-01 / 2025-05 | Roblox 官方：Hyperion 反篡改、Ban API、用 AI 模型识别异常行为及其小号；从 2025-05 起对检测到使用修改版客户端的账号自动处置，最重可封号 | [18] **[事实]** |

**[推测]** 这些案例连起来看，Roblox 生态的攻击目标在升级：**从玩家的物品（beaming），到账号批量转卖，再到开发者的整个游戏和 group**。原因是开发者账号同时控制收入（Robux 和 DevEx）、玩家触达和可以被植入恶意代码的资产，价值最高。社区里的“外包/招聘”文化和大量第三方工具（Python 库、插件），则提供了天然的诱饵。

### 5. 对大型 UGC 平台（如 Roblox）的启示

| # | 建议 | 理由 | 优先级 |
|---|---|---|---|
| 1 | **把开发者账号和 group 当作“金融账户”保护**：会话与设备绑定；转让 group 或游戏所有权、修改收款、修改 2FA 时强制再认证，并设冷却期和多渠道通知；提供“游戏所有权回滚”的快速通道 | 会话盗用绕过了 2FA 和 passkey；资产被盗后恢复慢，伤害放大 [17] | 高 |
| 2 | **指标完整性**：在发现排序、推荐和 Creator Store 排名里，对低可信账号贡献的访问、收藏、关注打折；向创作者公开刷量处置的透明度报告 | 刷量会误导玩家，也会误导 AI 搭建助手的资产检索（与 v2 线四相连） | 高 |
| 3 | **账号转售市场治理**：持续年龄保障，检测设备和行为突变，物品和 Robux 交易做风控（防洗钱），监测二级市场 | 已验证账号转售 [24]、61 万账号盗卖 [17b] | 高 |
| 4 | **站外诱饵情报**：监测针对 Roblox API 的恶意包（PyPI/npm）、假外挂和 Discord 招聘诱饵；与包管理平台和 Discord 建立下架通道 | MAL-2026-2512、`robase` [17][23] | 中高 |
| 5 | **Agent 访问治理**：Open Cloud、MCP 等接口要求 agent 有可验证身份（参照 Web Bot Auth）、按 scope 授权、可以一键撤销；高风险接口限速 | 只有 12% 的企业能暂停 agent [11]；伪装 agent 在增长 [10] | 中高 |
| 6 | **注册风控升级**：识别住宅代理和园区代理出口，做设备与行为一致性校验，用图谱发现账号农场 | 园区用代理获得美国 IP 注册账号 [6] | 中 |
| 7 | **合规映射**：跟踪欧盟 PSR“通知后未下架”的责任、英国欺诈广告准则（需先确认平台是否属于 Category 1）、澳大利亚 SPF 数字平台义务；建立欺诈内容通知与下架的 SLA 和留痕 | 平台开始进入赔付链 [15][16][19] | 中 |
| 8 | **面向未成年人的防钓鱼**：默认启用 passkey，在站内提示“官方绝不会索要验证码”，钓鱼域名快速下架 | 钓鱼页会实时索要 2FA [26] | 中 |

### 6. 展望

- **1–3 年 [推测]：**
  - 欧美执法继续沿“基础设施”路线打击：制裁对象会从电信、安保公司扩展到支付通道、代理服务商和云服务。
  - Agent 身份标准（签名 agent）会在支付和电商领域先落地，UGC 平台随后跟进。
  - 欧盟、英国、澳大利亚的平台责任条款陆续生效，2027 年是关键年份。
  - 深度伪造注入会让“单次活体检测”逐步退出高风险场景。
- **5–10 年 [推测]：**
  - 诈骗产业在地理上进一步分散（UNODC 已观察到向非洲、南亚、中东、太平洋岛国扩散 [4]）。
  - “人还是 agent”将不再是二元问题，风控对象会变成“谁授权的 agent、做了什么”。
  - 平台指标（热度、评分）需要“可信加权”，否则推荐系统和 AI 检索都会被系统性操纵。
- **值得观察的信号：**
  - 太子集团没收案的最终判决和受害者返还机制；
  - Xinbi 等担保市场的存续情况；
  - Ofcom 欺诈广告准则的最终声明（2027 年中前）；
  - 欧盟 PSR 在官方公报上的发布与生效日期；
  - 澳大利亚 SPF 数字平台准则定稿；
  - DataDome 和 Sumsub 下一年报告中 agent 相关指标的变化；
  - Roblox 是否公布刷量和盗号的治理数据，以及开发者资产被盗后的恢复时效。

### 7. v2 Section 7 待核清单中与本线相关的项：核验结果

| v2 原文 | 核验结果 | 状态 |
|---|---|---|
| 太子集团查扣金额 | 约 127,271 BTC，民事没收程序中，按 2025-10 起诉时价格约 150 亿美元；尚无最终判决；陈志已于 2026-01 被引渡到中国 [5][9][21] | ✅ 已核（金额已核，程序状态待更新） |
| “2026-12-16 美国制裁老挝电信运营商” | 财政部新闻稿日期为 **2026-12-15**，对象为 Laos Mobile Communications Sole Co Ltd，另有 5 家柬埔寨安保公司和 2 名负责人 [6] | ✅ 已核，日期需更正 |
| “2026-04 美国 Scam Center Strike Force 起诉缅甸园区经营者” | 2026-04-23，DOJ 起诉 Huang Xingshan、Jiang Wen Jie（Shunda 园区），限制超过 7 亿美元加密资产 [7] | ✅ 已核 |
| DataDome：+124%、8×+ | 与 2026-09-22 报告的数字一致（8× 是用 1,190 万 → 9,970 万推算的）[10] | ⚠️ 数字已核，仍属厂商数据 |
| Sumsub：篡改证件 17%（2024 年为 5%）、12% 能暂停 agent、53% 遇到过 agent 欺诈 | 与 Sumsub 2026 报告原页面一致 [11] | ⚠️ 数字已核，仍属厂商数据 |
| 已验证账号约 5 美元转售（与 Age 线交叉） | 2026-01 多家媒体报道 eBay 挂牌价约 3–8 美元 [24] | ✅ 已核 |
| OSV MAL-2026-2512 | 对应 PyPI 包 `roboat-utils`，是恶意克隆的 Roblox API 封装库（2026-04-08）[23] | ✅ 已核，含义已明确 |

### 8. 来源

1. SecurityWeek — FBI: Cybercrime losses neared $21 billion in 2025 (2026-04) https://www.securityweek.com/fbi-cybercrime-losses-neared-21-billion-in-2025/ ；The Block — FBI crypto-related losses $11.4B https://www.theblock.co/post/397134/fbi-says-crypto-related-fraud-losses-hit-record-11-4-billion-in-2025-with-seniors-bearing-the-brunt
2. FTC — FTC data show people reported losing $3.5 billion to imposter scams in 2025 (2026-06) https://www.ftc.gov/news-events/news/press-releases/2026/06/ftc-data-show-people-reported-losing-3-point-5-billion-imposter-scams-2025 ；FTC JEC testimony on the rising scam economy https://www.ftc.gov/system/files/ftc_gov/pdf/ftc-testimony-jec-hearing-on-the-rising-scam-economy.pdf
3. Infosecurity Magazine — Impersonation fraud drives record $17bn in crypto losses (Chainalysis, 2026-01) https://www.infosecurity-magazine.com/news/impersonation-fraud-record-17bn/ ；Decrypt https://decrypt.co/354624
4. AP via ClickOnDetroit — International criminal groups use technology to expand in and beyond Asia, UN report says (2026-07-21) https://www.clickondetroit.com/news/world/2026/07/21/international-criminal-groups-use-technology-to-expand-in-and-beyond-asia-un-report-says/ ；Decrypt https://decrypt.co/374140 ；Euronews (UNODC 2025-04) https://www.euronews.com/2025/04/21/asian-scam-operations-worth-35-billion-spreading-across-the-world-un-warns
5. TRM Labs — Operation Prince: Inside the global effort that led to the largest forfeiture in US history (2025-10-21) https://www.trmlabs.com/resources/blog/operation-prince-inside-the-global-effort-that-led-to-the-largest-forfeiture-in-us-history
6. U.S. Treasury — Treasury Targets Enablers of Human Trafficking and Scam Compounds (sb0711, 2026-12-15) https://home.treasury.gov/news/press-releases/sb0711
7. U.S. DOJ — Scam Center Strike Force Takes Major Actions Against Southeast Asian Scam Centers Targeting Americans (2026-04-23) https://www.justice.gov/opa/pr/scam-center-strike-force-takes-major-actions-against-southeast-asian-scam-centers-targeting
8. TRM Labs — How Telegram's ban on Huione and Xinbi has reshaped the guarantee services landscape https://www.trmlabs.com/resources/blog/how-telegrams-ban-on-huione-and-xinbi-has-reshaped-the-guarantee-services-landscape ；Flare — The Tudou succession https://flare.io/learn/resources/blog/tudou-succession-guarantee-marketplaces ；Chainalysis — Huione Group shutdown https://www.chainalysis.com/blog/huione-group-shutdown-future-of-crypto-scam-infrastructure/
9. U.S. Treasury — Treasury Further Dismantles Overseas Scam Operations Targeting Americans (sb0538, 2026-06-23) https://home.treasury.gov/news/press-releases/sb0538 ；HSF Kramer — OFAC expands sanctions on Prince Group https://www.hsfkramer.com/notes/sanctions/2026-posts/ofac-expands-sanctions-on-prince-group-tied-to-global-scam-operations
   - 9b. JD Supra — Prince Group bitcoin forfeiture: scam victims still have a path to recovery https://www.jdsupra.com/legalnews/prince-group-bitcoin-forfeiture-scam-7732029/
10. DataDome — State of Bot & Agent Security Report 2026 https://datadome.co/resources/bot-security-report/ ；SiliconANGLE (2026-09-22) https://siliconangle.com/2026/09/22/datadome-report-finds-bad-bot-traffic-growing-nine-times-faster-than-human-traffic/ ；Help Net Security (2026-09-23) https://www.helpnetsecurity.com/2026/09/23/datadome-growing-bad-bot-traffic-report/
11. Sumsub — Identity Fraud Report 2026 https://sumsub.com/identity-fraud-report-2026/
12. U.S. Secret Service — SIM farm takedown, NY tri-state (2025-09) https://www.secretservice.gov/node/9308 ；The Register https://www.theregister.com/2025/09/23/secret_service_sim_bust/
13. World Economic Forum — Unmasking Cybercrime: Strengthening Digital Identity Verification against Deepfakes (2026) https://reports.weforum.org/docs/WEF_Unmasking_Cybercrime_Strengthening_Digital_Identity_Verification_against_Deepfakes_2026.pdf
14. Visa — Trusted Agent Protocol (2025-10-14) https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html ；Cloudflare — Securing agentic commerce https://blog.cloudflare.com/secure-agentic-commerce/
15. Norton Rose Fulbright — PSD3 and PSR: From provisional agreement to 2026 readiness (2026-03) https://www.nortonrosefulbright.com/en/insights/publications/2026/03/psd3-and-psr-from-provisional-agreement-to-2026-readiness ；Stibbe https://www.stibbe.com/publications-and-insights/what-changes-now-that-the-european-parliament-has-adopted-psd3-and-the
16. Ofcom — Consultation: Fraudulent Advertising Codes of Practice (2026-07-10) https://www.ofcom.org.uk/online-safety/online-fraud/consultation-fraudulent-advertising-code-of-practice ；Lewis Silkin (2026-07-14) https://www.lewissilkin.com/insights/2026/07/14/ofcom-consults-about-draft-code-on-fraudulent-advertising-102nbfb
17. Malwarebytes — Roblox developers are losing entire games to malware attacks (2026-06-17) https://www.malwarebytes.com/blog/scams/2026/06/roblox-developers-are-losing-entire-games-to-malware-attacks
   - 17b. The Record — Ukrainian police detain hackers suspected of stealing thousands of Roblox accounts for resale (2026-04-28) https://therecord.media/ukraine-police-detain-hackers-suspected-of-stealing-roblox-accounts
18. Roblox DevForum（官方）— Preventing Account Farming and Exploits (2025-01-08) https://devforum.roblox.com/t/preventing-account-farming-and-exploits/3360580 ；An Update on Automated Action Against Modified Clients (2025-05-06) https://devforum.roblox.com/t/an-update-on-automated-action-against-modified-clients/3640609
19. Federal Register of Legislation (AU) — SPF Designation 2026 https://www.legislation.gov.au/F2026L00627/asmade ；SPF Rules 2026 https://www.legislation.gov.au/F2026L01140/asmade ；ASIC — SPF https://www.asic.gov.au/regulatory-resources/scams/scams-prevention-framework ；Baker McKenzie (2026-06) https://www.bakermckenzie.com/en/insight/publications/2026/06/australia-scams-prevention-draft-code-and-rules-released
20. Which? — Leaked Meta documents predicted 10% of its revenue came from scam ads (Reuters 报道转述) https://www.which.co.uk/news/article/meta-predicted-10-of-its-revenue-came-from-scam-ads-last-year-leaked-documents-show-aAbZ43n3bWRy
21. NBC News — Cambodia extradites alleged scam kingpin Chen Zhi to China (2026-01) https://www.nbcnews.com/world/asia/cambodia-extradites-alleged-scam-kingpin-chen-zhi-china-rcna252929 ；Global Initiative (2026-01-29) https://globalinitiative.net/analysis/will-chen-zhis-arrest-and-extradition-be-a-wake-up-call-for-scam-bosses-in-the-mekon
22. Arkose Labs — Roblox case study https://arkoselabs.com/resource/roblox-protects-meaningful-game-engagement-with-enforcement
23. OSV — MAL-2026-2512 (roboat-utils, PyPI, 2026-04-08) https://osv.dev/vulnerability/MAL-2026-2512
24. Daily Dot — Age-verified Roblox accounts on eBay (2026-01) https://www.dailydot.com/news/age-verified-roblox-accounts-ebay/ ；9to5Mac (2026-01-14) https://9to5mac.com/2026/01/14/act-surprised-roblox-ai-powered-age-verification-doesnt-protect-kids/
25. Roblox DevForum（社区）— Addressing botted followers, favorites, and stats across the platform (2026-08-10) https://devforum.roblox.com/t/addressing-botted-followers-favorites-and-stats-across-the-platform/4801409 ；Roblox bots using smaller games to bypass newly rolled out bot detection https://devforum.roblox.com/t/roblox-bots-using-smaller-games-to-bypass-newly-rolled-out-bot-detection/4839061
26. TELUS Wise — Gaming phishing scams (2026-09-03, 引 NordVPN 数据) https://www.telus.com/en/wise/resources/content/article/gaming-phishing-scams ；Digital Trends https://www.digitaltrends.com/gaming/scammers-are-going-after-young-roblox-players-and-their-robux/

---
v3 · 线三深度版 · 2026-12-17 · Field Researcher。本报告只用公开信息，不构成法律意见。厂商数据只说明趋势方向。
