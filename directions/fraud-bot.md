## Fraud 与 Bot 行业：产业链与对抗（深度版 v4 · 2026-12-21）

> 系列：Safety & Security Trends · 线三深度版，基于 [v2 总览](https://liugongxun5-collab.github.io/safety-security-trends-2026/) 第 4 节展开。
> 证据标注：**[事实]** 一手来源或多家可信来源一致 · **[待核]** 只有二手、厂商或社区来源 · **[推测]** 本报告的判断。厂商数据只说明趋势方向。方括号数字对应文末来源。本报告只用公开信息，不包含任何非公开或内部信息。
> **v4 变更（2026-12-21）**：按 Liu 的反馈，明确区分 **bot（恶意 / 作弊的自动化）** 和 **agent（中性：可以是授权的，也可以是被滥用的）**。新增 §1.3 分类框架和流量统计拆解，新增 §2.3 分道防御框架，并相应改写 §0、§2.2、§5、§6。

### 0. 一段话结论

2025–2026 年，fraud 与 bot 行业有三个结构性变化。**第一，诈骗变成一个有上下游的产业。** 东南亚强迫劳动园区负责“生产”，Telegram 担保市场和稳定币负责“清算”，代理 IP、SIM 和账号农场负责“分发”。美国 2025 年报告的网络犯罪损失约 209 亿美元，其中加密投资诈骗约 72 亿美元。投资诈骗大类共约 86.5 亿美元，居正式分类首位 [1]。**第二，执法从抓人转向打基础设施。** 2025-10 太子集团一案中，美方就已由美国政府控制的比特币提起 DOJ 当时规模最大的民事没收诉讼（127,271 BTC，起诉时约 150 亿美元）；2026 年制裁对象扩展到给园区拉网线的老挝电信商和看守园区的安保公司 [5][6][7]。**第三，自动化流量要分成“恶意 bot”和“agent”两类来看。** “自动化已超过一半流量”不等于“恶意流量过半”。在 Imperva/Thales 样本中，2025 年自动化占全部观察流量约 53%，厂商判定的恶意自动化占全部观察流量约 40%。该厂商另报，可识别的合法 AI 自动化约占其样本会话流量的 2%，其中包括爬虫 [30][31]。恶意 bot 开始冒充 agent，正规 agent 也会被劫持或越界使用。防御的重点因此不是“拦掉所有自动化”，而是按**身份、授权、意图、行为**分道处理：让授权 agent 走专用通道，对滥用 agent 收紧权限，对恶意 bot 直接阻断 [推测]。对 Roblox 这样的 UGC 平台，公开个案显示玩家账号和开发者资产均面临风险。治理的抓手是三件事：会话绑定与关键操作再认证、按账号可信度给指标打折（同时把 agent 产生的互动和人类互动分开统计）、agent 的身份与授权分道治理 [推测]。

### 1. 现状与威胁

#### 1.1 规模：损失在涨，统计只看到一部分

| 指标 | 数值 | 来源 / 标注 |
|---|---|---|
| FBI IC3 2025 年网络犯罪报告损失 | 约 208.8 亿美元，100.9 万件投诉（2024 年为 166 亿） | [1] **[事实]**（FBI IC3 年报） |
| 其中加密投资诈骗 | 约 72 亿美元，属于损失约 86.5 亿美元的投资诈骗大类 | [1] **[事实]** |
| IC3 标记为“AI 相关”的投诉 | 22,364 件，调整后损失 8.93 亿美元 | [1] **[事实]**（FBI IC3 年报） |
| FTC 2025 年消费者报告欺诈损失 | 约 159 亿美元，历史新高；冒充类 35 亿；投资类 79 亿 | [2] **[事实]** |
| Chainalysis：2025 年加密诈骗收入 | 链上可追踪部分至少 140 亿美元，预计可能超过 170 亿；冒充类链上流入同比约 +1,400% | [3] **[待核]**（厂商 2026 年 1 月估算） |
| UNODC 2026-07 评估：东亚、东南亚、澳大利亚和新西兰的 2025 年诈骗损失 | 883 亿至 1,141 亿美元；园区里发现来自至少 80 个国家和地区的人员 | [4] **[待核]**（UNODC 新闻稿列出估算，完整报告方法仍待核） |

**[推测]** 以上统计口径不同，不能相加。IC3 和 FTC 所收集的报告损失上升，漏报会影响对实际规模的估算（FTC 自己估计 2024 年的真实欺诈成本可能接近 1,959 亿美元 [2]）。

#### 1.2 产业链：五个环节

```
获客/触达            信任建立            收割                  清算/洗钱                 基础设施
社媒/广告/游戏内 →   杀猪盘话术、冒充、 →  假投资平台、ATO、 →   稳定币 + Telegram 担保 →  代理IP/住宅代理、SIM农场、
私信、钓鱼页        深度伪造音视频       账号与虚拟物品转卖     市场、地下钱庄            账号农场、园区网络与安保
```

- **生产端：强迫劳动园区。** 美财政部 2026-12-15 披露，老挝电信商 Laos Mobile 从泰国一侧拉网线，接入缅甸 Tai Chang 1.0 园区，并提供代理服务，让园区里的人**以美国 IP 注册美国社交媒体账号**，再去诈骗美国人。柬埔寨的安保公司负责看守园区，防止被贩运的人逃跑 [6] **[事实]**。对平台而言，这条记录说明“IP 地理位置”这一信号已经被系统性伪造 **[推测]**。
- **清算端：担保市场。** Telegram 于 2025-05 封禁了 Huione Guarantee 和 Xinbi Guarantee；FinCEN 于 2025-10 对 Huione 集团发布 311 条款最终规则，把它切出美元体系 [5][8]。此后交易量先流向 Tudou 担保，Tudou 据报 2026-01 停止运营，Xinbi 又回到 Telegram，日流入量大涨 [8] **[待核]**。**[推测]** 这类市场打掉一个就冒出下一个，执法可以抬高成本，但很难让它们消失。
- **分发端：代理、SIM 和账号。** 美国特勤局 2025-09 在纽约周边查获 300 多台 SIM 服务器和约 10 万张 SIM 卡 [12] **[事实]**。该案公开披露的风险涉及通信干扰和匿名通信。

#### 1.3 Bot 与 Agent：先分清楚，再谈数字（v4 新增）

> **本报告的用词约定（按 Liu 的反馈修订）**
> - **Bot**：专指**恶意或作弊的自动化**，目的是不当获利或攻击。例如撞库、卡测、抢购倒卖、批量注册账号、刷量、外挂和自动刷资源、诈骗私信群发。
> - **Agent**：中性概念，指**代表某个主体（用户或企业）执行任务的 AI 自动化**。它可以是好的（用户授权、在授权范围内办事），也可以是坏的（被滥用、被劫持或被恶意部署）。
> - **良性自动化**：搜索引擎爬虫、可用性监控、合作方 API 调用等。它们在厂商报告里通常算作 “good bot”，本报告为避免和“bot = 恶意”混淆，统一称为良性自动化。
>
> 下文凡引用厂商原文 “bot” 时，都会注明厂商的口径。厂商口径的 “bot” 往往等于“所有自动化”，不等于本报告的“恶意 bot”。

##### 1.3.1 分类框架：四类自动化

| 类别 | 定义 | 典型例子 | 身份 | 授权 | 意图 / 行为 |
|---|---|---|---|---|---|
| ① 良性自动化 | 自我声明、遵守站点规则的非交易型自动化 | 搜索爬虫、监控探针、已备案的合作方集成 | 已声明，通常可验证（反向 DNS、IP 段、签名） | 站点默许或明确允许（robots.txt、API 协议） | 读取为主，频率可预期 |
| ② 合法 / 授权 agent | 代表**一个真实用户或企业**、在其授权范围内办事的 AI agent | 用户让助手查页面、比价、下单；用户在 Studio 里让 AI 助手搭场景；经签名的支付 agent（Visa TAP、Mastercard Agent Pay）[14] | 可验证身份（例如 Web Bot Auth 签名）[27] | 用户授权，最好还有平台授权（OAuth scope） | 任务明确，行为与授权一致 |
| ③ 滥用 agent | **本身是 agent，但被用来越权、违规或作恶**，分三种 | a. **越界**：产品是正规的，但绕过站点规则，例如 Cloudflare 指称的未声明抓取，Perplexity 对该指控有异议 [28]；b. **被劫持**：正规 agent 被提示注入等恶意指令操纵 [11]；c. **被恶意部署**：攻击者用 agent 框架做撞库、批量注册、诈骗对话 | 可能真实，也可能伪造 | 超出或冒用授权 | 行为偏离声明的任务 |
| ④ 恶意 bot | **为不当获利或攻击专门打造**的自动化 | 撞库与账号接管、卡测、抢购倒卖、账号农场、刷访问 / 收藏 / 关注、外挂与自动刷资源、钓鱼私信群发 | 通常匿名或伪装（含伪装成 agent [10]） | 无 | 攻击或作弊 |

三点说明：

1. **分类单位是“会话或请求”，不是“工具”。** 同一套浏览器自动化（如 Playwright、无头 Chrome）可以属于②，也可以属于④。只看技术指纹分不出好坏，**要看身份、授权、意图、行为四个维度** [推测]。
2. **Amazon 诉 Perplexity 涉及用户授权与平台访问权限。** 地区法院于 2026-03-09 签发初步禁令。第九巡回法院于 08-04 撤销禁令并发回续审。就当时的桌面 Comet 证据，法院认为是用户借助助手访问 Amazon，Amazon 难以证明 Perplexity 自身构成 CFAA/CDAFA 所涉的访问 [29]。地区法院 11-30 部分准许驳回动议，驳回依托桌面浏览器的联邦 CFAA 主张，保留 iOS 相关 CFAA 主张、加州 CDAFA 及干预合同关系主张，并解除证据开示暂停。被告 12-14 提交答辩，公开案卷截至 12-21 仍显示案件在继续 [29b] **[事实]**。
3. **④正在冒充②。** DataDome 观测到，2026-02 至 07 伪装成 AI agent 的流量增长了 45% [10] **[待核]**。只要“自称是 agent”就能放行，恶意 bot 就会大量换上这件外衣。所以身份必须**可验证**，不能只靠 User-Agent 自报。

##### 1.3.2 统计拆解：“51% / 37%”到底在说什么

| 来源与数字 | 厂商口径下 “bot” 指什么 | 对应本报告的哪一类 | 怎么读 |
|---|---|---|---|
| **Imperva《2024 Bad Bot Report》（2023 年数据）：自动化 49.6%，恶意 32.0%，良性 17.6%，人类 50.4%** | 厂商观察到的流量构成 | 未按本文四类拆分 | 采用当年报告公布值 [30] **[厂商样本]** |
| **Imperva《2025 Bad Bot Report》（2024 年数据）：自动化 51%，恶意 37%，良性 14%，人类 49%** | 37% 和 14% 的分母均为厂商观察到的全部流量 | 未按本文四类拆分 | 37% 是厂商判定为恶意的自动化占全部观察流量的比例 [30] **[厂商样本]** |
| **Thales《2026 Bad Bot Report》（2025 年数据）：自动化约 53%，恶意 40%，良性 13%，人类 47%** | 同上 | 未按本文四类拆分 | 2023–2025 年，厂商判定的恶意自动化占比分别为 32%、37%、40% [30] **[厂商样本]** |
| **Imperva/Thales：可识别的合法 AI 自动化约占样本总会话流量的 2%** | 2026 年报另列 2025 年可识别 AI 流量的构成，85% 为 AI 爬虫、15% 为按需抓取程序 | 爬虫和按需抓取与 ①、② 有重合 | 该口径无法单独估算获得用户授权的 agent 或其增速 [31] **[厂商样本]** |
| **Cloudflare Radar 2026：HTML 请求中约 60% 来自自动化。在流量稳定的站点，人类请求增长 27%，自动化请求增长 94%** | 60% 观察 HTML。两项增速覆盖稳定站点的所有内容类型 | 未按本文四类拆分 | 2026 年 11 月，搜索爬虫和 AI 训练爬虫分别占已验证自动化请求的 19% 和 18%。报告所覆盖的第四季度，Claude 平均占 AI agent 请求的约 50% [32] **[厂商样本]** |
| **DataDome 2026：“bad bot” +124%** | 恶意自动化 | ④（+部分③） | 只代表 DataDome 客户站点 [10] **[待核]** |
| **DataDome 2026：客户站点登录页的 AI bot 月请求量由 1 月的 1,190 万升至 6 月的 9,970 万，约为 8.4 倍** | 包含可能合法的 AI 自动化活动 | 未按本文四类拆分 | 这是请求量变化，来源未给出其中的攻击占比 [10] **[厂商样本]** |
| **HUMAN 2026：其客户样本中，2025 年 AI agent 和 agentic browser 流量同比增长 7,851%** | 厂商识别的 AI agent 及 agentic browser 流量 | 未公布授权与滥用拆分 | 按低基数计算的同比增速 [33] **[厂商样本]** |
| **Akamai 2026：2025 年 7–12 月，商业行业占 Akamai 网络观察到的 AI bot 流量 47.9%** | 47.9% 的分母是该网络的全部 AI bot 流量。训练爬虫占商业行业 AI bot 检测触发事件的 70% 以上 | 未按本文四类拆分 | 两个比例使用不同的统计范围 [34] **[厂商样本]** |
| **Sumsub 2026：53% 的受访企业发现或怀疑过 agent 相关欺诈。遭遇者中 49% 表示遇到正常 agent 被恶意指令操纵** | 企业问卷，包含疑似事件 | 后一项与 ③b 相关 | 这是受访企业占比 [11] **[厂商样本]** |

**拆解结论 [推测]：**

- **Imperva 样本的自动化和恶意自动化都以全部观察流量为分母。** 2024–2025 年厂商判定为恶意的比例为 37–40%。分类可能有漏报或误报，目前引用资料没有给出误差幅度。
- **约 2% 是 Imperva 样本中的可识别合法 AI 自动化会话流量。** 授权 agent 的规模与误伤风险需要单独测量。
- **本表所引数据没有可直接量化“③滥用 agent”在总流量中占比的指标。**
- **各家数字口径不同（请求 / 会话 / 客户站点 / 全网），不能相互比较或相加**，只能看方向。

##### 1.3.3 其他身份与欺诈数据（沿用）

- **[待核]** DataDome 抽测热门网站：65.3% 一类恶意 bot 都拦不住，能拦住全部 10 类的只有 2.4%。测试方法比往年有调整，不宜跨年比较 [10]。
- **[待核]** Sumsub《Identity Fraud Report 2026》[11]（已核对厂商原页面）：
  - 全球身份欺诈率连续两年下降：2024 年 2.6%，2025 年 2.2%，2026 年 1.6%；
  - 在 Sumsub 观测中，数字篡改证件占确认欺诈的 17%（2024 年为 5%），深度伪造同比 +31%；
  - 只有 37% 的企业核验是谁授权了某个 agent，只有 12% 能暂停 agent。
- **[事实]** 世界经济论坛的 Cybercrime Atlas 把深度伪造列为数字身份核验风险 [13]。对平台而言，验证采集链路完整性可以作为活体检测的补充 **[推测]**。

Sumsub 样本中，身份欺诈率在下降，确认欺诈的复杂度指数却从 2.1 升到 2.2 [11]。单点检测对 UGC 平台的局限有多大，需要用平台自己的数据验证 **[推测]**。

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

1. **被盗会话可被用于接管账号。** 窃密木马偷的是已登录的会话 token，可以绕过 2FA 和 passkey [17] **[事实]**。防御方向是设备绑定会话（DBSC、token binding）和关键操作再认证 **[推测]**。
2. **Agent 身份。** 问题从“它是不是自动化”变成“它是谁的 agent、被授权做什么”。Web Bot Auth 已在 IETF 进入工作组草案阶段，让 agent 用 HTTP 消息签名证明身份 [27] **[事实]**；Cloudflare 据此设立了 “signed agents” 分类 [27b] **[事实]**。灰色地带在于，恶意 bot 冒充 agent 本身就是一种新攻击 [10]。
3. **注入攻击与活体检测。** 虚拟摄像头和仿真器注入正在规模化，单次活体检测不再够用，需要检测采集链路的完整性 [13]。
4. **IP 与地理信号失效。** 财政部披露园区使用代理服务呈现美国 IP [6] **[事实]**，所以单靠 IP 的风控价值在下降 **[推测]**。
5. **图谱与群体检测。** 账号农场、刷量和洗钱网络都是“群体”行为，单账号模型看不出来。Roblox 公开介绍了异常行为检测及关联小号的治理措施[18] **[事实]**。

#### 2.3 防御框架：从“拦 bot”到“按身份、授权、意图、行为分道”（v4 新增）

**原则 [推测]：** 不能把所有自动化一刀切拦掉。合法 agent 会越来越多地代表付费用户和创作者办事，误伤它们就是误伤用户。对四类自动化，应该用四个问题依次分流：

| 维度 | 要回答的问题 | 可用信号 / 机制 |
|---|---|---|
| 身份 | 它是谁？能不能验证？ | Web Bot Auth / HTTP 消息签名、已验证 bot 名单、mTLS、API 密钥；User-Agent 自报**不算**验证 [27] |
| 授权 | 代表谁？被允许做什么？ | OAuth 委托授权与细粒度 scope、用户和平台的双重授权、可随时撤销；支付侧的 agent 意图标签（浏览还是支付）[14] |
| 意图 | 这一次想做什么？与授权一致吗？ | 声明的任务类型、请求的端点组合；高风险动作（转账、改密、转让资产）单独识别 |
| 行为 | 实际做了什么？风险多高？ | 频率与速度、路径异常、跨账号关联、与历史基线的偏离、是否触发提示注入特征 |

**分道处置矩阵 [推测]：**

| 情形 | 处置 |
|---|---|
| 身份可验证 + 有授权 + 行为在授权范围内（②） | **放行，走 agent 专用通道**：按 scope 限速，留审计日志；高风险动作仍需真人确认 |
| 身份可验证，但越权或行为异常（③a / ③b） | **降级而非封禁**：收窄权限、加 step-up、通知授权它的用户或企业；反复违规再吊销密钥 |
| 身份无法验证，但行为温和（未签名 agent 或良性自动化） | **限制通道**：只读、低配额、引导对方完成签名注册；不对敏感端点开放 |
| 伪装身份或行为明显恶意（④、③c） | **阻断**，并把指纹、账号和资金线索沉淀为情报 |

**衡量指标也要跟着变 [推测]：** 除了“拦住多少 bot”，还要看“误伤了多少授权 agent”（误报率）、“被劫持 agent 多久能撤销”（处置时效），以及“恶意 bot 冒充 agent 的拦截率”。

### 3. 法规与执法动态

| 辖区 | 动作 | 对平台意味着什么 | 标注 |
|---|---|---|---|
| 美国 · 行政令 | E.O. 14390（2026-03-06）《打击针对美国公民的网络犯罪、欺诈与掠夺性计划》，要求全政府协同打击海外诈骗网络 | 制裁、没收、起诉的节奏会持续加快 | [6] **[事实]** |
| 美国 · DOJ Scam Center Strike Force | 2025-11 成立；2026-04-23 起诉缅甸 Shunda 园区的两名经营者，同批通报还包括查封招募用的 Telegram 频道和 503 个假投资网站。DOJ 与合作方披露累计限制超过 7 亿美元、涉嫌与诈骗洗钱相关的加密资产 | 平台上的账号、频道、域名都会成为执法对象和取证来源 | [7] **[事实]** |
| 美国 · OFAC | 2025-10 美国 OFAC 在与英国协调的行动中制裁 146 个与太子集团有关的目标；2026-06-23 追加 9 人 26 实体；2026-12-15 制裁 Laos Mobile 及 5 家柬埔寨安保公司 | 制裁名单开始覆盖“基础设施提供方” | [6][9] **[事实]** |
| 美国 · FinCEN | 对 Huione 的 311 条款最终规则（2025-10）；2026-06 提议修订对 Huione Group 的定义 [9c] | 限制 Huione 直接或间接使用美国代理银行服务 | [9c] **[事实]** |
| 欧盟 · PSR | 欧洲议会 2026-12-15 二读通过，12-16 签署，截至 12-17 待《官方公报》刊登。第 61 条规定支付服务商按 DSA 通知程序通报。第 82(2) 条规定，托管服务商在不满足 DSA 第 6(1) 条免责条件且非法内容导致第 57 或 60 条所涉欺诈交易时，应补偿支付服务商。第 62 条另规定超大型在线平台和搜索引擎的受监管金融广告资质核验 | 第 124 条规定刊登后第 20 天生效，一般在生效 21 个月后适用 | [15] **[事实]** |
| 英国 · Ofcom | 《在线安全法》欺诈广告行为准则草案（2026-07-10 至 10-02 征求意见），适用于 Category 1 和 2A 服务。Ofcom 计划最迟 2027 年中发布最终声明 | 大平台需要有广告库、账号完整性和申诉机制 | [16] **[事实]** |
| 澳大利亚 · 诈骗防范框架（SPF） | 已指定符合定义的即时通信、互联网搜索和社交媒体服务。通常还须满足服务平均每月 20 万澳大利亚活跃用户及集团总收入至少 10 亿澳元的门槛。指定文件以游戏的附属聊天和社交互动为排除示例，Roblox 各服务须按实际功能判断 | 适用主体自 2026-09-01 须加入 AFCA 外部争议解决机制，多数义务自 2027-03-31 起适用，其他义务预计于 2027 年底前陆续适用 | [19] **[事实]** |

**[推测]** 这些变化将防诈责任延伸到部分托管、通信和支付服务。欧盟 PSR 规定特定条件下支付机构可追偿，澳大利亚 SPF 为符合条件的投诉提供争议解决及救济渠道，各辖区的触发条件不同 [15][16][19]。路透社 2025-11 报道，Meta 内部文件预估约 10%（约 160 亿美元）的年收入来自诈骗和违禁品广告，Meta 称这个估算“粗糙且过度宽泛” [20]。

### 4. 具体案例

#### 4.1 太子集团（Prince Group）：v2 待核项“查扣金额”的核验结果

- **[事实]** 2025-10-14，美国纽约东区联邦法院公开起诉书，指控太子集团创始人陈志犯电信及电子通信欺诈共谋（wire fraud conspiracy）和洗钱共谋。同日，美方对 **约 127,271 BTC** 提起民事没收，起诉时价值约 150 亿美元，DOJ 称这是其当时规模最大的没收诉讼，公告时比特币已由美国政府控制 [5]。
- **[待核]** TRM Labs 将涉案比特币与 2020 年 LuBian 矿池事件联系起来。关于资金当时如何转移，属于该机构的分析 [5]。
- **[事实]** 柬埔寨内政部于 2026-01-07 对外宣布，陈志已于 01-06 应中方请求被捕并被移交中国 [21]。
- **[事实]** 纽约东区联邦法院 2026-09-25 在 ECF 506 中裁定九名申索人未证明其对涉案比特币的所有权主张，并指出政府胜诉后，符合条件的受害者可申请行政返还。12-04 的公开案卷综述列出尚待审理的动议及上诉。截至 12-17，可查公开材料未见最终没收判决 [9b]。
- **核验结论：** “查扣金额”应写成“**约 127,271 BTC（民事没收程序中，按 2025-10 起诉时价格约 150 亿美元，美元价值随币价波动）**”。不宜写成“已没收 150 亿美元”。

#### 4.2 园区基础设施打击：Laos Mobile（2026-12-15）

- **[事实]** OFAC 将为园区提供网络和代理服务的电信运营商列入制裁名单 [6]。v2 写的“2026-12-16”应更正为 **2026-12-15**（以财政部新闻稿日期为准）。
- **[推测]** 启示：该案表明平台注册风控需要结合 IP 以外的证据。注册风控需要识别住宅代理和数据中心代理，也需要做设备与行为的一致性校验。

#### 4.3 Roblox 生态：资产、账号、开发者

| 案例 | 时间 | 手法 | 标注 |
|---|---|---|---|
| 乌克兰 Roblox 盗号案 | 2026-04 警方通报，2026-09 检方更新 | 检方称三名嫌疑人在 2025-05 至 2026-04 窃取了超过 61 万个账号的访问凭据，并涉嫌转售账号 | [17b] **[事实]**（指控及调查范围） |
| 开发者失去游戏和群组控制权 | 2026-06 媒体报道 | 404 Media 采访的开发者报告称，账号被接管，游戏、群组和 Robux 余额受影响 | [17] **[事实]**（报道的个案，恢复时效尚无平台总体数据） |
| PyPI 恶意包 `roboat-utils`（MAL-2026-2512） | OSV 于 2026-04-08 发布记录 | OSV 将该包标为恶意 Roblox API 封装库所用的依赖 | [23] **[事实]** |
| 声称通过年龄检查的账号在 eBay 挂牌 | 2026-01 | Daily Dot 报道的挂牌样本为 2.99 至 19.99 美元，其中一例为 5 美元。WIRED 观察到约 4 美元的挂牌 | [24] **[事实]**（报道所见挂牌价） |
| 平台指标被刷 | 2026 | 社区反映关注数、收藏数、group 成员数、商品数据被刷，把玩家引向低质或诈骗游戏 | [25] **[待核]**（社区帖，非官方） |
| 钓鱼案例 | 2026 年报道 | 媒体报道了以 Roblox 为目标的钓鱼活动 | [26] **[待核]**（普遍性需要独立数据） |
| 平台侧反制 | 2025-01 / 2025-05 | Roblox 官方：Hyperion 反篡改、Ban API、用 AI 模型识别异常行为及其小号；从 2025-05 起对检测到使用修改版客户端的账号自动处置，最重可封号 | [18] **[事实]** |

**[推测]** 开发者账号同时控制游戏、玩家触达及收入，个案提示平台应将开发者资产纳入重点防护。现有案例缺少按年、按目标分类的可比事件数据。

### 5. 对大型 UGC 平台（如 Roblox）的启示

**先把四类自动化对应到 UGC 平台的场景 [推测]：**

| 类别 | 在 Roblox 类平台上的样子 | 治理目标 |
|---|---|---|
| ① 良性自动化 | 搜索引擎抓取公开页面、创作者自建的监控和数据分析 | 放行，限速 |
| ② 授权 agent | 创作者通过 Studio MCP 或 Open Cloud 让 AI 助手搭场景、查资产、改脚本；家长或用户授权的助手查询账号信息 | **服务好**：专用通道、明确 scope、审计日志 |
| ③ 滥用 agent | 用 AI agent 批量生成低质或违规内容、自动和未成年人进行诈骗对话；正规助手被资产描述里的提示注入操纵，插入恶意资产（与 v2 线四相连） | **收紧**：越权降级、劫持后可快速撤销、通知授权方 |
| ④ 恶意 bot | 账号农场、刷访问 / 收藏 / 关注、外挂和自动刷资源、撞库盗号、钓鱼私信群发、抢购倒卖限量物品 | **阻断**，并做团伙溯源 |


| # | 建议 | 理由 | 优先级 |
|---|---|---|---|
| 1 | **把开发者账号和 group 当作“金融账户”保护**：会话与设备绑定；转让 group 或游戏所有权、修改收款、修改 2FA 时强制再认证，并设冷却期和多渠道通知；提供“游戏所有权回滚”的快速通道 | 会话盗用绕过了 2FA 和 passkey；资产被盗后恢复慢，伤害放大 [17] | 高 |
| 2 | **指标完整性**：在发现排序、推荐和 Creator Store 排名里，对低可信账号贡献的访问、收藏、关注打折；**把 agent 产生的互动（例如 AI 助手检索、插入资产）和人类互动分开计数**，避免合法 agent 推高热度；向创作者公开刷量处置的透明度报告 | 社区报告提示刷量风险。它影响 Creator Store 或 AI 助手检索的程度仍待验证（参见 v2 线四） | 高 |
| 3 | **账号转售市场治理**：持续年龄保障，检测设备和行为突变，物品和 Robux 交易做风控（防洗钱），监测二级市场 | 已验证账号转售 [24]、61 万账号盗卖 [17b] | 高 |
| 4 | **站外诱饵情报**：监测针对 Roblox API 的恶意包（PyPI/npm）、假外挂和 Discord 招聘诱饵；与包管理平台和 Discord 建立下架通道 | MAL-2026-2512、`robase` [17][23] | 中高 |
| 5 | **Agent 分道治理（不是一刀切拦截）**：Open Cloud、Studio MCP 等接口为授权 agent 提供专用通道，要求可验证身份（参照 Web Bot Auth）、按 scope 授权、能一键撤销；交易、资产转让、改安全设置等高风险动作要求真人确认；未签名的自动化走只读、低配额通道；对冒充 agent 的恶意 bot 直接阻断（见 §2.3） | Imperva 的约 2% 涵盖爬虫等可识别的合法 AI 自动化，授权 agent 的占比仍待测量 [31]；只有 12% 的企业能暂停 agent [11]；冒充 agent 的流量在增长 [10] | 高 |
| 6 | **注册风控升级**：识别住宅代理和园区代理出口，做设备与行为一致性校验，用图谱发现账号农场 | 园区用代理获得美国 IP 注册账号 [6] | 中 |
| 7 | **合规映射**：跟踪欧盟 PSR“通知后未下架”的责任、英国欺诈广告准则（需先确认平台是否属于 Category 1）、澳大利亚 SPF 的服务范围与数字平台义务；建立欺诈内容通知与下架的 SLA 和留痕 | 平台开始进入赔付链 [15][16][19] | 中 |
| 8 | **面向未成年人的防钓鱼**：默认启用 passkey，在站内提示“官方绝不会索要验证码”，钓鱼域名快速下架 | 钓鱼页会实时索要 2FA [26] | 中 |

### 6. 展望

- **1–3 年 [推测]：**
  - 欧美执法继续沿“基础设施”路线打击：制裁对象会从电信、安保公司扩展到支付通道、代理服务商和云服务。
  - Agent 身份标准（签名 agent）会在支付和电商领域先落地，UGC 平台随后跟进。“已验证 agent”会从 bot 管理产品里独立出来，成为单独的流量类别和计费、限速对象。
  - “用户授权”与“平台授权”的冲突（如 Amazon 诉 Perplexity）会在判例和平台条款里逐步定型；大平台会倾向于用条款要求 agent 自我标识，并为授权 agent 开放官方接口 [29]。
  - 2027 年关注澳大利亚 SPF 和英国 Ofcom 的实施节点。欧盟 PSR 的通常适用日期取决于《官方公报》刊登日。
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
  - DataDome 和 Sumsub 下一年报告中 agent 相关指标的变化，以及是否有厂商开始单独统计“滥用 agent”；
  - Imperva 下一版报告中“可识别的合法 AI 自动化”在样本会话流量中的占比能否从约 2% 明显上升；
  - IETF Web Bot Auth 草案的进展和主流 agent 厂商的签名覆盖率；
  - Amazon 诉 Perplexity 的后续裁决；
  - Roblox 是否公布刷量和盗号的治理数据，以及开发者资产被盗后的恢复时效。

### 7. v2 Section 7 待核清单中与本线相关的项：核验结果

| v2 原文 | 核验结果 | 状态 |
|---|---|---|
| 太子集团查扣金额 | 约 127,271 BTC，民事没收程序中，按 2025-10 起诉时价格约 150 亿美元；尚无最终判决；柬埔寨于 2026-01-07 公告称陈志前一日被移交中国 [5][9b][21] | ✅ 已核（金额已核，程序状态待更新） |
| “2026-12-16 美国制裁老挝电信运营商” | 财政部新闻稿日期为 **2026-12-15**，对象为 Laos Mobile Communications Sole Co Ltd，另有 5 家柬埔寨安保公司和 2 名负责人 [6] | ✅ 已核，日期需更正 |
| “2026-04 美国 Scam Center Strike Force 起诉缅甸园区经营者” | 2026-04-23，DOJ 公布对 Huang Xingshan、Jiang Wen Jie（Shunda 园区）的刑事指控，并通报跨机构累计限制超过 7 亿美元加密资产 [7] | ✅ 已核 |
| DataDome：+124%、8×+ | 与 2026-09-22 报告的数字一致（8× 是用 1,190 万 → 9,970 万推算的）[10] | ⚠️ 数字已核，仍属厂商数据 |
| Sumsub：篡改证件 17%（2024 年为 5%）、12% 能暂停 agent、53% 的受访企业发现或怀疑存在相关欺诈 | 与 Sumsub 2026 报告原页面一致 [11] | ⚠️ 数字已核，仍属厂商数据 |
| 已验证账号约 5 美元转售（与 Age 线交叉） | Daily Dot 报道一例 5 美元挂牌，所列样本为 2.99 至 19.99 美元 [24] | ✅ 已核 |
| OSV MAL-2026-2512 | 对应 PyPI 包 `roboat-utils`，是恶意 Roblox API 封装库使用的依赖（OSV 记录发布于 2026-04-08）[23] | ✅ 已核，含义已明确 |

### 8. 来源

1. FBI IC3 — 2025 Annual Report https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf
2. FTC — FTC data show people reported losing $3.5 billion to imposter scams in 2025 (2026-06) https://www.ftc.gov/news-events/news/press-releases/2026/06/ftc-data-show-people-reported-losing-3-point-5-billion-imposter-scams-2025 ；FTC JEC testimony on the rising scam economy https://www.ftc.gov/system/files/ftc_gov/pdf/ftc-testimony-jec-hearing-on-the-rising-scam-economy.pdf
3. Chainalysis — 2026 Crypto Crime Report, Scams https://www.chainalysis.com/blog/crypto-scams-2026/
4. UNODC 新闻稿（经 PublicNow 分发） https://www.publicnow.com/view/2362E5AE1040544993D03403F48FC18ADD1C1DE1 ；AP https://apnews.com/article/7b096f2a77f73f7e1cea428db056049a
5. 美国 DOJ — 陈志起诉书与民事没收公告 https://www.justice.gov/opa/pr/chairman-prince-group-indicted-operating-cambodian-forced-labor-scam-compounds-engaged ；TRM Labs — Operation Prince: Inside the global effort that led to the largest forfeiture in US history (2025-10-21) https://www.trmlabs.com/resources/blog/operation-prince-inside-the-global-effort-that-led-to-the-largest-forfeiture-in-us-history
6. U.S. Treasury — Treasury Targets Enablers of Human Trafficking and Scam Compounds (sb0711, 2026-12-15) https://home.treasury.gov/news/press-releases/sb0711
7. U.S. DOJ — Scam Center Strike Force Takes Major Actions Against Southeast Asian Scam Centers Targeting Americans (2026-04-23) https://www.justice.gov/opa/pr/scam-center-strike-force-takes-major-actions-against-southeast-asian-scam-centers-targeting
8. TRM Labs — How Telegram's ban on Huione and Xinbi has reshaped the guarantee services landscape https://www.trmlabs.com/resources/blog/how-telegrams-ban-on-huione-and-xinbi-has-reshaped-the-guarantee-services-landscape ；Flare — The Tudou succession https://flare.io/learn/resources/blog/tudou-succession-guarantee-marketplaces ；Chainalysis — Huione Group shutdown https://www.chainalysis.com/blog/huione-group-shutdown-future-of-crypto-scam-infrastructure/
9. U.S. Treasury — 2025-10 美英协调行动 https://home.treasury.gov/news/press-releases/sb0278 ；Treasury Further Dismantles Overseas Scam Operations Targeting Americans (sb0538, 2026-06-23) https://home.treasury.gov/news/press-releases/sb0538 ；HSF Kramer — OFAC expands sanctions on Prince Group https://www.hsfkramer.com/notes/sanctions/2026-posts/ofac-expands-sanctions-on-prince-group-tied-to-global-scam-operations
   - 9b. 美国纽约东区联邦法院 — ECF 506 https://www.govinfo.gov/content/pkg/USCOURTS-nyed-1_25-cv-05745/pdf/USCOURTS-nyed-1_25-cv-05745-1.pdf ；Marin & Murphy（12-04 案卷综述） https://marinmurphylaw.com/prince-group-bitcoin-forfeiture-scam-victims-recovery
   - 9c. FinCEN — Huione Group 最终规则 https://www.fincen.gov/news/news-releases/fincen-issues-final-rule-severing-huione-group-us-financial-system/ ；定义修订的征求意见公告 https://www.fincen.gov/news/news-releases/fincen-extends-comment-period-proposed-rule-amend-definition-huione-group
10. DataDome — State of Bot & Agent Security Report 2026 https://datadome.co/resources/bot-and-agent-security-report/ ；SiliconANGLE (2026-09-22) https://siliconangle.com/2026/09/22/datadome-report-finds-bad-bot-traffic-growing-nine-times-faster-than-human-traffic/ ；Help Net Security (2026-09-23) https://www.helpnetsecurity.com/2026/09/23/datadome-growing-bad-bot-traffic-report/
11. Sumsub — Identity Fraud Report 2026 https://sumsub.com/identity-fraud-report-2026/
12. The Register — 转述美国特勤局的 SIM 农场公告（2025-09） https://www.theregister.com/2025/09/23/secret_service_sim_bust/
13. World Economic Forum — Cybercrime Atlas, Unmasking Cybercrime https://initiatives.weforum.org/cybercrime-atlas/
14. Visa — Trusted Agent Protocol (2025-10-14) https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html ；Cloudflare — Securing agentic commerce https://blog.cloudflare.com/secure-agentic-commerce/
15. 欧洲议会 — 立法程序 2023/0210(COD) https://oeil.europarl.europa.eu/oeil/ga/procedure-file?reference=2023%2F0210%28COD%29 ；欧盟理事会 — 08543/1/2026 REV 1，第 61、62、82、124 条 https://data.consilium.europa.eu/doc/document/ST-8543-2026-REV-1/en/pdf
16. Ofcom — Consultation: Fraudulent Advertising Codes of Practice (2026-07-10) https://www.ofcom.org.uk/online-safety/online-fraud/consultation-fraudulent-advertising-code-of-practice ；Lewis Silkin (2026-07-14) https://www.lewissilkin.com/insights/2026/07/14/ofcom-consults-about-draft-code-on-fraudulent-advertising-102nbfb
17. 404 Media — Hackers Are Hijacking Entire Roblox Games Now https://www.404media.co/hackers-are-hijacking-entire-roblox-games-now/ ；Malwarebytes — Roblox developers are losing entire games to malware attacks (2026-06-17) https://www.malwarebytes.com/blog/scams/2026/06/roblox-developers-are-losing-entire-games-to-malware-attacks
   - 17b. The Record — Ukrainian police detain hackers suspected of stealing thousands of Roblox accounts for resale (2026-04-28) https://therecord.media/ukraine-police-detain-hackers-suspected-of-stealing-roblox-accounts ；检方 9 月更新（The Record） https://therecord.media/ukraine-roblox-hacker-arrested ；乌克兰网络警察 https://cyberpolice.gov.ua/news/prodaly-vykradeni-igrovi-akaunty-na--mln-grn-policzejski-lvivshhyny-zatrymaly-xakerske-ugrupovannya-5090/
18. Roblox DevForum（官方）— Preventing Account Farming and Exploits (2025-01-08) https://devforum.roblox.com/t/preventing-account-farming-and-exploits/3360580 ；An Update on Automated Action Against Modified Clients (2025-05-06) https://devforum.roblox.com/t/an-update-on-automated-action-against-modified-clients/3640609
19. 澳大利亚联邦立法登记册 — Designation 2026，第 5–7、15、103 条 https://www.legislation.gov.au/F2026L00627/asmade/text ；SPF Rules 2026，第 1-5、1-6、3-10 条 https://www.legislation.gov.au/F2026L01140/asmade/text ；ASIC 实施时间表 https://www.asic.gov.au/regulatory-resources/scams/scams-prevention-framework
20. Which? — Leaked Meta documents predicted 10% of its revenue came from scam ads (Reuters 报道转述) https://www.which.co.uk/news/article/meta-predicted-10-of-its-revenue-came-from-scam-ads-last-year-leaked-documents-show-aAbZ43n3bWRy
21. AP — Cambodia extradites alleged scam kingpin Chen Zhi to China (2026-01-07) https://apnews.com/article/b32da55af90841d6b2b95cc6334f3fa7 ；Global Initiative (2026-01-29) https://globalinitiative.net/analysis/will-chen-zhis-arrest-and-extradition-be-a-wake-up-call-for-scam-bosses-in-the-mekon
22. Arkose Labs — Roblox case study https://www.arkoselabs.com/resource/roblox-protects-meaningful-game-engagement-with-enforcement-case-study
23. OSV — MAL-2026-2512 (roboat-utils, PyPI, 2026-04-08) https://osv.dev/vulnerability/MAL-2026-2512
24. Daily Dot — Age-verified Roblox accounts on eBay (2026-01) https://www.dailydot.com/news/age-verified-roblox-accounts-ebay/ ；9to5Mac (2026-01-14) https://9to5mac.com/2026/01/14/act-surprised-roblox-ai-powered-age-verification-doesnt-protect-kids/
25. Roblox DevForum（社区）— Addressing botted followers, favorites, and stats across the platform (2026-08-10) https://devforum.roblox.com/t/addressing-botted-followers-favorites-and-stats-across-the-platform/4801409
26. TELUS Wise — Gaming phishing scams (2026-09-03, 引 NordVPN 数据) https://www.telus.com/en/wise/resources/content/article/gaming-phishing-scams ；Digital Trends https://www.digitaltrends.com/gaming/scammers-are-going-after-young-roblox-players-and-their-robux/
27. IETF — HTTP Message Signatures for automated traffic（工作组 Internet-Draft） https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/
   - 27b. Cloudflare — The age of agents: cryptographically recognizing agent traffic（signed agents，2025-08-28） https://blog.cloudflare.com/signed-agents/
28. Cloudflare — Perplexity is using stealth, undeclared crawlers to evade website no-crawl directives（2025-08-04，Cloudflare 单方指控，Perplexity 有异议） https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/ ；Perplexity 对指控的回应（ITPro） https://www.itpro.com/security/privacy/perplexity-hits-back-at-cloudflare-amid-claims-of-website-stealth-crawling-to-dodge-ai-blocks
29. 美国加州北区联邦地区法院 — 初步禁令（2026-03-09） https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_25-cv-09514/pdf/USCOURTS-cand-3_25-cv-09514-0.pdf ；第九巡回法院 — 26-1444（2026-08-04） https://cdn.ca9.uscourts.gov/datastore/opinions/2026/08/04/26-1444.pdf
   - 29b. 美国加州北区联邦地区法院 — ECF 142（2026-11-30） https://www.courthousenews.com/wp-content/uploads/2026/11/j-maxine-chesney-order.pdf ；公开案卷索引 https://casemagic.ai/case/cand/3-25-cv-09514
30. Imperva — 2024 Bad Bot Report，第 6 页 https://portal.climbcs.eu/content/climb-wp/content/vendor-page/imperva/Imperva-2024-Bad-Bot-Report.pdf#page=6 ；2025 Bad Bot Report，第 5 页 https://www.imperva.com/resources/lp/2025-Bad-Bot-Report.pdf ；Thales — 2026 Bad Bot Report，第 7 页 https://irp.cdn-website.com/711a67a7/files/uploaded/2026-Thales-Bad-Bot-Report.pdf#page=7
31. Imperva — AI Bot Traffic: Which Bots to Allow or Block（可识别的合法 AI 自动化约占样本会话流量的 2%） https://www.imperva.com/blog/ai-bot-traffic-which-bots-to-trust/ ；2026 Bad Bot Report，第 14 页 https://irp.cdn-website.com/711a67a7/files/uploaded/2026-Thales-Bad-Bot-Report.pdf#page=14
32. Cloudflare — A year in milliseconds: 2026 Radar Year in Review（2026-12-16） https://blog.cloudflare.com/radar-2026-year-in-review/
33. HUMAN Security — 2026 State of AI Traffic & Cyberthreat Benchmark Report https://www.humansecurity.com/learn/resources/2026-state-of-ai-traffic-cyberthreat-benchmarks/
34. Akamai — Commerce becomes the epicenter for AI bot attacks and agentic fraud in 2026（SOTI，2026-07-15） https://www.akamai.com/newsroom/press-release/akamai-research-commerce-becomes-the-epicenter-for-ai-bot-attacks-and-agentic-fraud-in-2026 ；Akamai 后续说明 https://www.akamai.com/blog/ai/silent-agents-are-already-on-your-site

---
v4 · 线三深度版 · 2026-12-21（v3：2026-12-17）· Field Researcher。本报告只用公开信息，不构成法律意见。厂商数据只说明趋势方向。
