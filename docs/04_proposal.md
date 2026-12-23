# 南京农业大学研究生开题报告

| 项目 | 内容 |
| :--- | :--- |
| **论文题目** | 基于水稻病害监测的无人机施药处方生成与作业技术 |
| **姓　　名** | FCZ |
| **学　　号** | 2026819136 |
| **指导教师** | 朱艳、刘小军、余向阳 |
| **一级学科** | 农学 |
| **二级学科** | 农业工程与信息技术 |
| **开题日期** | 待学院确定 |

---

## 一、课题来源及选题依据

### 1.1 课题来源

自选工程应用课题（研究经费由课题组经费支持）。

### 1.2 研究目的、必要性和重要性、意义

水稻是我国核心口粮作物，稳产高产关乎国家粮食安全。我国南方及长江中下游稻区生育期温湿度高，稻瘟病、纹枯病、白叶枯病与害虫常同期并发，防控滞后易致减产[1]。在农村劳动力老龄化与集约种植背景下，稻田植保精准化已成为绿色高产的迫切需求。

传统地面机械在湿软水田通行受阻、压苗严重，而“全田均匀恒量施药”忽视病害空间异质性[2,3]，无差别满喷会降低附着率、推高成本并加剧退水污染[4,5]。破解“保防效”与“减药量”矛盾，催生了低空遥感驱动的植保无人机精准变量施药（Variable-Rate Spraying, VRS）。

多旋翼植保机不损稻苗、地形适应强且雾化灵活，已在水稻统防统治中规模化应用[1,6]。结合低空遥感、人工复核与局部聚集特征实施差异化喷液，在受危害区按需提档、健康稻田保留预防基础档、非稻与禁喷区严格 0 值停喷[7,8]，提供了绿色减药路径。

然而，遥感监测向可靠变量作业转化仍存三层断层。上游偏重单病精分[9,10]，与多病并发下“恒浓度变液量”预混作业脱节，倒伏、缺株等非病异常若直接赋药易致误喷风险[11,12]；中游网格聚合多采均值或标量占比阈值，难辨同占比下的连片斑块与分散噪点，缺不规则有效面积下的保护分区、预算分配与流量约束一体化设计[7,13,14]，且高速往返下执行时延会诱发边界错位[15-17]；下游大疆系列等商用闭源植保机第三方接口止于文件级静态导入，无逐航段逗号分隔值（CSV）、移动端开发套件（MSDK）或负载开发套件（PSDK）喷洒泵控官方通道，既有实践多依赖商业地理信息系统（GIS）软件接力或额外硬件改装[13,14,18]，难在低成本零改装下规范落地。

上述断层制约工程落地：缺喷幅、稳流与不规则边界协同约束，过细网格、低档退化或粗导出压零均损害施药质量[14,18,19]；若将离线方向仿真混同实机控制或把方向偏移烘焙进静态栅格，遇绕障、重规划或航向反转将令误差翻倍；商业 GIS 与改装门槛也使研究止步离线制图[5,7,20]。

面向专硕应用导向，课题保留现题目，前端限定大类轻量识别与人工复核，核心聚焦两项可证伪方法与低门槛端云业务流程，将**三亚真田标注、实际大疆机型导入（候选 T50 预案）与空地清水过渡带验证列为必做**（防效归扩展），提供边界清晰、实证支撑的零改装方案。

### 1.3 国内外研究现状与核心缺口凝练

国内外研究围绕空间感知、处方转化与执行评估三环节展开[5,7,8]（按模块详述见第七章文献综述），近五年进展暴露三大核心缺口：

1. **上游监测重受控单病、轻多异常混发与复核隔离**：大量研究追求单一稻病高精度[10,13,21]，但人工智能（AI）跨田独立测试稀缺[9]；真实多异常混发稻田光谱混叠明显（如 5 类分割平均交并比 mIoU 仅 62.88%[11]），而单随机森林（RF）或植被指数自然断点（如归一化植被指数 NDVI、红边归一化植被指数 NDREI）已具备较强工程性价比[13,22]。故前端宜采用轻量大类二分并强化人工复核以隔离非病异常[11,12]。
2. **中游处方聚合与闭源执行适配双重缺位**：受载荷与算力制约（早期在线视觉识别单帧耗时 0.116 s[23]），稻田实践普遍走图基离线路线[4,7,13,14]。但标量均值[24]与覆盖率阈值[19,25]对像元空间重排不敏感；植物流行病学证实稻瘟病具 5–10 m 空间自相关[26]、纹枯病呈强聚集近邻扩展[27]，同时警示快速空传病害仍宜均喷[28]，表明空间聚集仅支撑抗噪优先而非“大斑必加药”；现有稻田先例缺不规则有效面积三路分流、双源禁喷与 $Q=0.006DvW$ 流量包络解耦[4,14,29]。执行侧，高速响应滞后导致入口错位[15,18]，前瞻补偿依赖改阀且未计零区[16,17]，强迎风可使偏移反向[30]；在闭源商用机仅支持文件级导入前提下，亟须转向响应失配评估、安全工作域识别与静态适配解耦。
3. **下游缺乏零商业 GIS 的一体化软件流程与局部核查手段**：既有商用落地高度依赖商业软件手工接力[14]或止步数字文件[13]，开源 Web 工具止于静态追肥图[20]，外挂树莓派改装成本高且限速 1 m/s[18,31]；同时整行总量统计易掩盖单格局部错位[32]。因此，构建轻量化端云软件业务流程、隔离回读审计器并补齐最低限度真实稻田与大疆系列空地清水验证，具有明确应用价值。

---

## 二、课题研究方案

### 2.1 具体的研究目标与双模式预算隔离声明

立足单人 6–12 个月、15,000 元经费、零硬件改装及商用机闭源接口约束，本课题的**总体目标**是：面向水稻多病并发“恒浓度变液量”混药场景，攻关不规则有效面积一体化处方聚合与闭源边界下的响应失配评估/静态适配方法，交付端云一体化软件业务流程原型，并完成**三亚真实稻田标注、实际大疆机型文件导入与空地清水过渡带验证**三项必做实证。分解为四项递进目标：

1. **轻量识别与分级复核（模块 1，M1）**：实现多光谱与红绿蓝可见光（RGB）适配、双源硬禁喷并集、大类二分与乐观锁复核；严分确定禁喷与信息不足待复核，设时限与逾期农艺兜底。
2. **两项收敛方法（模块 2，M2）**：**创新点 1（I1）**构建不规则有效面积下的保护分区、预算分配与流量约束一体化聚合，用强基线与四消融证增量；**创新点 2（I2）**构建闭源边界下的响应失配评估、仿真可行安全工作域识别（给定模型、参数范围与判据下，`I2-Dir`）与无方向静态适配（`I2-Stat`）双轨框架，严禁将仿真效果表述为实机提升。
3. **减重端云流程与离线审计（模块 3，M3）**：以单主机后端 + 响应式 Web GIS + 隔离审计器替代商业 GIS（Android 轻壳与弱网续传选做），实现软件业务闭环与文件级交付（L1 层；直连 L2 默认禁用）。
4. **必做真田与大疆实机验证**：2027 年 3 月前确认具体大疆机型并备齐导入包，3 月窗口完成三亚 1–2 块真田标注、实际机型官方导入（候选 T50 链预案，机型不同须重核）及空地 ≥3 次清水沉积与禁喷区核查（缺直接证据不认物理关泵；防效归扩展），设第 9 月补测止损（表 2-1、§2.5）。

> **【醒目声明：双模式预算与档位严格隔离】**  
> - **模式 S（Tier 1 合成隔离基准，已冻结）**：仅用于隔离检 I1 聚集优先与 I2 普通零区 $Z_0$ 拖尾，沿用冻结精确档位 `0 / 10 / 20 L/ha`（显示 `0 / 约 0.67 / 约 1.33 L/亩`），**$B = 0.08 V_{\text{full}}$ 仅适用于模式 S，且不引入农艺基础档兜底**（不动冻结判据）。  
> - **模式 A（实际农艺预防基础档，应用默认）**：健康有效区保留非零预防基础档 $D_{\text{base}}>0$（基础液量约 $0.5 V_{\text{full}}$），**严禁套用 $0.08 V_{\text{full}}$**；总预算写为 $B_{\text{agro}} = V_{\text{base}} + B_{\text{inc}}$，明示待复核有效面积预留规则以防重复计量，放行前须复验预算、包络下限、跃迁与硬禁喷 `0` 值不可覆盖。

表 2-1 分层列出核心目标与参照；经核查存疑数值（[15]总均误/均方根误差 RMSE、[14]总量/节药率、[29]室内均误）均剔除。详细公式、种子与故障清单见唯一事实来源（SSOT）[docs/03_experiment.md](03_experiment.md) 及 [技术附录](appendix.md)。

**表 2-1 本课题研究目标与代表性前人工作对比表**

| 证据层级 | 前人代表参照 | 本课题核心目标（详 §2.5 与附录 A/B） |
| :--- | :--- | :--- |
| **M1 识别与复核** | Aziz 等[22]三分类（差 6.88%）；Li 等[11]5 类 mIoU 62.88% | RGB 降级合规 100%、非法计算 0；硬禁喷/拒喷放行严格为 0；待复核执行 24 h 内且起飞前（先到为准）复核或签认兜底，任何变更须复验预算与安全约束；缺真值不报实景精度 |
| **I1 一体化聚合** | Liang 等[13]30 格止于文件；Nikolić 等[19]最大似然分类（MLC）；[26-28]聚集与快传边界；Guo 等[14]低档不均 | 唯一分流 100%、包络越界 0；`[模式 S]` 异质面积 × 三情景固定预算上限 $B=0.08V_{\text{full}}$ 全样本 24/24 比 `A0/A1_shared/A1_perscale/A2` 与四消融（不主张双门槛优于 `A1_perscale`）；`[模式 A]` 辅验预防基础档与禁喷 `0` 值严分 |
| **I2 失配评估与静态适配** | Wang 等[16]改阀前瞻滞后 3.87→0.32 m、非零准确率 SA 91.56%–97.32%；Zhang 等[17]框架 | `I2-Dir` CSV 仅离线评估与工作域识别（绝不称实机提升），按冻结工程标准与全 24 图跨模型测试（5 层红线含 $U\le 35\%$）划安全域与阻断域；`I2-Stat` 单列评估跳档、保护与稳流 |
| **M3 端云与审计** | Zhang 等[20]WebUI；Guo 等[14]3 款商业 GIS；Poss 等[32]整行 RMSE 7.2%–7.7% | 四类必选验收（Android/弱网选做）：耗时 $\le 120\text{ s}$、内存 $\le 2\text{ GiB}$、同步 $\le 5\text{ s}$、冲突 100% 拒写；审计 11 静/7 动全达标；L1 `.tif/.tfw ≤10 MB`（`L/亩` 主单位附 `1 L/亩=15 L/ha`）常规 $g\le\min(W/2,2\text{ m})$，超限过两阶段三指标门控 |
| **必做真田与实机验证** | 郭朝贺等[4]分期；Lyu 等[18]1 m/s 覆率 8.96%–16.69%；候选 T50 链 `.tif/.tfw ≤10 MB` | **2027 年 3 月三亚窗口（资源已确认可用/可协调，第 9 月止损）**：① 1–2 块真田（面积待确认）标注与校核；② 实际大疆机型导入（T50 候选预案、不同须重核）；③ 空地 ≥3 次清水沉积过渡、联合禁喷区沉积与总量核查（无直接证据不认物理关泵）；**防效归扩展** |

> **表注（共用符号）**：主单位 `L/亩`（`1 L/亩 = 15 L/ha`）。$G$ 真值需求，$P$ 计划剂量（$D_{\text{plan}}$），$Y$ 回放剂量，$D_{\max}$ 最高档，$V_{(\cdot)}(f)=\sum_i A(i\cap\cdot)f_i/10000$（L），$V_{\text{full}}$ 满档基数；$R/N$ 高/非热点有效区，$L_R=V_R([G-P]_+)$、$L_N=V_N([P-G]_+)$、$H=L_R/V_R(G)$、$C=\Delta L_R+\Delta L_N$（百分点 `pp`）；$T/Z_0$ 正目标与普通零区，$Z=V_{Z_0}(Y)/V_T(P)$、$U=V_T([P-Y]_+)/V_T(P)$。

### 2.2 研究内容与拟采取的研究方法

本课题围绕三大模块展开，全部地理重算与算法求解收敛于服务端：

**（1）模块一（M1）：轻量健康识别与分级人机复核（工程输入底座）**
- **多源接入与波段降级**：响应式 Web 前端上传多光谱公开数据集或计划田间采集正射裁片（OpenDroneMap 拼接选做），核验坐标参考系统（CRS）/仿射变换/NoData 并将 `EPSG:4326` 转至当地米制平面（通用横轴墨卡托投影 UTM / CGCS2000）支持 `512×512` 流式分块；多光谱启用归一化红边指数（NDRE）/NDVI/比值植被指数（RVI），纯 RGB 自动降级为可见光特征并禁用缺失指数。
- **双源硬禁喷与轻量二分**：前端支持 GeoJSON 边界微调与挖孔，服务端将“人工边界外/水塘/障碍”与“自动阈值非稻候选”取并集生成唯一硬禁喷层 `HARD_NO_SPRAY`（缺源阻断）；默认采无标注阈值或 Jenks 自然断点“健康/疑似受害”二分，连通域按完整作业格取窗防切格。
- **区分“确定禁喷”与“信息不足”的分级复核机制**：
  - *确定禁喷（永久严格 `0` 值）*：双源 `HARD_NO_SPRAY` 与经人工确认的倒伏、缺株等非病害异常 `REJECTED_NO_SPRAY` 全程严格 `0` 值停喷，严禁被任何施药档覆盖。
  - *信息不足待复核（`REVIEW_REQUIRED`）*：疑似非病害异常与低覆盖残格（$0<r_{\text{valid}}<0.20$）属信息不足而非确定禁喷。服务端以 `task_version` 乐观锁控迁移，放行前默认锁零 `LOCKED_ZERO_UNREVIEWED`，须于**处方生成后 24 h 内且不晚于起飞前（以先到者为准）**人工判别（`APPROVED_DISEASE` 不豁免低覆盖门槛；`REJECTED_NO_SPRAY` 转禁喷）。逾期无法复核须由负责人/农艺人员显式签认择一兜底：① **预防基础档兜底（`FALLBACK_BASE_UNREVIEWED`）**（仅限硬禁喷外有效区、不提档；对无法可靠区分可施药有效区与确定禁喷区的混合残格，不得整格施用基础档）；或 ② **延后作业/停喷待查（`DEFERRED_NO_SPRAY`）**。**放行硬约束**：任何复核或签认引起状态、有效面积或剂量变化时，放行前须重算实际施液总量，复验对应模式预算上限（模式 A 明确待复核有效面积预留与计入规则、防重复计量）、流量可行性、跃迁与硬禁喷不可覆盖约束；复验不过禁止导出，须重分预算或延后。模式 S 冻结不引入农艺兜底；变更自动作废旧 L1 包。

**（2）模块二（M2）：一体化处方聚合与闭源边界下的响应失配评估/静态适配（核心创新）**
在恒浓度变液量、热点提档授权及**实际农艺保留预防基础档**（主单位 `L/亩`、保留 `1 L/亩=15 L/ha`，与硬禁喷 `0` 值严格分离）下实施两级建模：
- **不规则有效面积一体化聚合（I1）**：按航向与喷幅 $W$ 划格并剔除硬禁喷、拒喷与未签认区得有效面积 $A_{\text{valid}}$ 及占比 $r_{\text{valid}}$，执行三路封闭分流（$A_{\text{valid}}=0$ 置 0；$0<r_{\text{valid}}<0.20$ 入低覆盖复核；$r_{\text{valid}}\ge 0.20$ 入档并下传保护子区）。提取病害占比 $\rho$、最大 8 连通面积 $A_{\max}$ 与 $\kappa=A_{\max}/A_{\text{valid}}$，按 **`[0,t), [t,0.60), [0.60,1]` 规则假设**映至互斥多档——**明确标注该分级映射与提档幅度为现阶段受控工程规则假设，真实大田用量档位须由农艺专家规则、登记标签与独立田试支撑**。模式 A 最低施药档取预防基础档 $D_{\text{base}}>0$（总预算 $B_{\text{agro}}=V_{\text{base}}+B_{\text{inc}}$）；模式 S 沿用冻结隔离档位 `0 / 约 0.67 / 约 1.33 L/亩`（精确 `0 / 10 / 20 L/ha`，总预算上限 $B=0.08V_{\text{full}}$）。满足聚集条件时 +1 级封顶并**冻结 $D_{\text{ref}}$**，再据 $Q=0.09 D_{\text{mu}} v W = 0.006DvW$ 与参数化稳流包络——**明确标注仿真采用的 `0.8–2.0 L/min`（4 m/s、4 m 喷幅下约 `0.56–1.39 L/亩` 即 `8.33–20.83 L/ha`）为受控仿真假设区间**（落于候选机型大疆 T50 单泵 0–12 L/min 参考范围内，非实机实测稳流曲线，机型不同须重核）——仅对非零施药档钳位得 $D_{\text{plan}}$ 并复核分段航速。
- **闭源边界下的响应失配评估、工作域识别（`I2-Dir`）与静态适配（`I2-Stat`）**：鉴于大疆系列（以候选机型 T50 调研为例）闭源机无 CSV/MSDK/PSDK 喷控官方通道且往返航向相反，严禁默认将方向偏移烘焙进静态栅格，拆为两支：① **`I2-Dir`（离线仿真评估与工作域识别）**沿各段航向投影 $D_{\text{plan}}$，以模式 A 纯移位为主算子（防在[16] 0.97 s 叠惯性），以一阶惯性加纯滞后模型（FOPDT，模式 B）、启停不对称与 ±10% 变速作必做跨模型回放（尾窗 $\ge 24\text{ m}$；硬保护前置锁零，模式 B 截断上限约 `0.0013 L/亩` 即冻结 `0.02 L/ha`）；在 1 s 驻留/保护模板上于 `[0.75, 1.25]` s 开展 3/5/9 点搜索与二级 $L_1$ 损失平局裁决（细则见附录 A/B），并按无绕行 5 层离线红线树划定前馈有效工作域与阻断域。**`I2-Dir` 输出 CSV 仅用于离线仿真评估与独立审计，绝不宣称进入闭源飞控或带来实机作业提升**。② **`I2-Stat`（面向 L1 的无方向静态适配）**仅用最短可执行斑块、稳流包络与对称缓冲过滤静态 $D_{\text{plan}}$ 交 L1，**明确不抵消方向性时延**，分设基线评估。部署退避仅由可观测前置（缺标定时延 `lag_unknown`、强风逆向风险 `wind_reversal_risk`[30]、实飞过渡带极差 $>0.5\text{ m}$）触发。

**（3）模块三（M3）：减重端云业务流程、L1 交付与隔离审计（工程交付载体）**
- **减重端云架构**：单主机 Python 应用程序接口（API）+ SQLite 乐观锁 + 单串行命令行接口（CLI）进程 + 一套兼容桌面与手机浏览器的响应式 Web GIS（支持局域网离线运行；轮询参数见附录 B；Android 轻壳与弱网续传列选做）。
- **L1 严分声称、步长门控与候选 T50 三层边界**：具体大疆机型确认列 2027 年 3 月前前置里程碑；候选机型 T50 调研（详附录 C.2，若实际机型非 T50 须重核导入链与包络）分三层——*官方公开*（云平台 `.tif/.tfw ≤10 MB` 经 App 下载；生成端 2–5 档默认 `1 m×1 m`、智图 `5 m×5 m` 三档；候选 T50 喷幅 4–11 m、单泵 0–12 L/min、实时动态定位 RTK ±10 cm；支持不喷区与单侧喷洒；无 CSV/MSDK/PSDK 泵控）、*二手线索*（PIX4Dfields SD 卡路径，禁移用 T40/T20P `DJI\RX`）与*未公开*（像元编码、CRS、NoData、0 值关泵、最小分区、导入后分辨率、飞控前馈与逐位置日志）。据此：**仅未压缩 Float32 `.tif/.tfw`（预案 `≤10 MB`、`L/亩` 附 `1 L/亩=15 L/ha`）对接官方导入（按实际机型复核并经实机验证）**，`GeoJSON/JSON` 仅 GIS 溯源，`CSV` 仅仿真；设计层不喷区矢量+栅格 0 值双重约束（**取得直接执行证据前严禁称“双保险已确保停喷”**）。常规步长 $g\le g_{\text{std,max}}=\min(W/2,2\text{ m})$，**超限入降级兼容模式**，于导出与导入重采样两阶段按精确相交面积核面积损失（$>10\%$）、液量偏差（$>10\%$）与热点保留（$<85\%$，附录 B），无法核算标 `DEVICE_ADAPTATION_UNVERIFIED`。L2 默认禁用。
- **代码隔离独立审计器**：独立进程只读 CSV、参照包与冻结配置，输出总量、局部/50% 穿越偏移、硬保护与失配四维报告（故障清单见附录 B.3）。

### 2.3 拟解决的关键问题与特色创新点

#### 2.3.1 拟解决的关键问题

1. **不规则有效面积下的多约束一体化处方聚合**：如何在异质有效面积、双源硬禁喷、信息不足复核与流量包络多重约束下实现封闭分流、预算分配与抗噪优先，并避免循环验证与归因混同；
2. **闭源执行边界下的响应失配量化与静态适配**：在商用机无逐航段泵控通道条件下，如何科学评估滞后/惯性/启停不对称/变速引发的边界错位、识别前馈安全工作域，并与无方向 L1 静态适配严格解耦；
3. **低门槛软件业务流程与最低限度实机证据贯通**：如何在零商业 GIS、零改装与 15,000 元经费约束下贯通端云复核互锁、L1 保真门控、独立审计与三亚真田/大疆系列空地清水最低限度验证。

#### 2.3.2 特色创新点（2 项收敛可证伪方法，与 02/03 完全同步）

学术创新严格聚焦模块 2 的 2 项方法创新（模块 1、3 为软件工程底座与交付载体）：

1. **创新点 1（I1）：不规则有效面积约束下的保护分区、预算分配与流量约束一体化处方聚合方法**
   - **针对不足**：标量均值[24]与覆盖率阈值[19,25]对像元空间重排不敏感，[13]未披露混合格公式，[4][14]缺面向不规则田块的像素级三路分流、双源硬禁喷/分级复核与流量包络解耦机制。
   - **核心方法与收缩主张**：将不规则有效面积三路封闭分流、双源硬禁喷与信息不足分级复核、局部聚集抗噪优先、原目标 $D_{\text{ref}}$ 冻结及 $Q=0.09 D_{\text{mu}} v W$ 非零包络钳位 $D_{\text{plan}}$ 整合为可追溯一体化框架。在固定预算下，空间聚集仅作候选资源分配辅助依据并通过代理指标评价，与实际适宜施药量及防效的关系仍须独立田试验证（[26] 5–10 m 自相关不直接证明 2/4/8 m 最优）。**明确不再以“双门槛优于逐尺度单面积 `A1_perscale`”为主张**：通过并列强基线（`A0 / A1_shared / A1_perscale / A2`）与四项独立消融（抗噪、低覆盖锁零、双源保护、单因子门槛）分别证明一体化组合与各子组件增量，双门槛仅定位为跨 2/4/8 m 统一参数化工程配置选项。
   - **边界与退路**：模式 S（$B=0.08V_{\text{full}}$）与模式 A（预防基础档 $B_{\text{agro}}=V_{\text{base}}+B_{\text{inc}}$）严格隔离；反相关压力情景（`neg`）如实披露退化边界并保留软件关闭聚集提档开关。

2. **创新点 2（I2）：闭源执行边界下的响应失配评估、安全工作域识别与静态适配方法**
   - **针对不足**：高速滞后致入口错位[15,16]，二维统一平移或默认方向烘焙进静态图遇往返反转/重规划令误差翻倍；[16]依赖改阀且 SA 不含零区，[17]缺水稻零改装闭源边界下的跨模型失配红线与静态适配解耦框架。
   - **核心方法与主张边界**：立足商用机仅支持静态文件导入的闭源边界，将**离线响应失配评估与安全工作域识别（`I2-Dir`）**与**面向 L1 的无方向静态适配（`I2-Stat`）**彻底解耦——前者在公共硬保护/1 s 驻留模板、临界短段平移与同区间多情景搜索框架下，结合必做跨模型失配测试（模式 B 惯性、启停不对称、±10% 变速）与无绕行 5 层离线红线树（含不可交易 $U\le 35\%$）量化失配代价并界定前馈有效工作域与阻断域；后者面向闭源 L1 实施最短可执行斑块、稳流包络与对称缓冲过滤并单设基线。**严格限定 `I2-Dir` 仿真结果仅证明算法机制评估与工作域识别价值，绝不表述为大疆实机作业提升**；若多情景调优未过冻结工程标准，诚实退回 `B1`（标称前瞻）+ 约束模板 + 退避协议。

### 2.4 技术路线

课题沿“轻量分类与分级复核 → 一体化聚合 → 响应失配仿真评估与静态适配双轨解耦 → 减重端云业务流程与隔离审计 → 仿真+必做最低限度实机双层验证”推进，总体技术路线见图 2-1。

```mermaid
flowchart TD
    A["数据源：多光谱公开数据集 / 合成地块（开发100-107；留出300-323）\n必做实采：三亚研究院1-2块真实稻田（2027-03窗口，面积待确认）与三级标注"] --> B1
    subgraph M1["模块1：轻量健康识别与分级人机复核（工程底座）"]
        B1["4326转米制双轨与波段自检/RGB降级"] --> B2["双源HARD_NO_SPRAY并集与自然断点二分"]
        B2 --> B3["禁喷永久锁0｜信息不足区24h内且起飞前复核/签认+放行约束复验"]
    end
    B3 -->|"健康图+禁喷层+复核签认"| C1
    subgraph M2["模块2：收敛核心方法（I1一体化聚合 + I2评估/适配双轨）"]
        C1["创新点1（I1）：不规则有效面积保护分区+预算分配+流量约束一体化\n模式S(0.08V_full)与模式A(预防基础档)严格隔离｜D_ref→D_plan"] --> C2D["创新点2评估支（I2-Dir｜离线失配评估与安全工作域识别）\n硬保护/驻留模板+短段平移+多情景+跨模型5层红线"]
        C1 --> C2S["创新点2适配支（I2-Stat｜闭源L1无方向静态适配）\n最短可执行斑块/稳流包络/对称缓冲（不抵消方向时延）"]
    end
    P["航线/响应假设与可观测退避标志"] --> C2D
    C2D -->|"SwathInstructionSchema v1 CSV\n（仅离线仿真评估与审计，不入闭源飞控、不称实机提升）"| D2
    C2S -->|"无方向合规D_plan"| D1
    subgraph M3["模块3：减重端云业务流程、L1交付与离线仿真—审计链"]
        D1["单主机后端+SQLite乐观锁+响应式Web GIS\n（桌面/手机浏览器；Android壳与弱网续传选做）"] --> D3["L1合规包（仅.tif/.tfw预案≤10MB、L/亩对接官方链，机型不同须重核）\ng≤min(W/2,2m)常规 / 超限入两阶段三指标降级门控\n设计层不喷区+0值双重约束｜GeoJSON/JSON仅GIS溯源"]
        D2["代码隔离独立回读审计器\n（四维报告+11静/7动故障注入）"]
    end
    C1 -.->|"版本化独立参照包"| D2
    D2 --> E1["Tier 1 算法仿真与软件验收：I1三情景四消融 + I2跨模型工作域 + 端云四类必选验收"]
    D3 --> E1
    D3 -->|"必做实证（2027-03三亚窗口，第9月止损）"| E2["必做实机验证（3月前先锁大疆机型）：①三亚真田标注与校核 → ②实际机型导入（候选T50预案） → ③空地≥3次清水过渡带与联合禁喷区观测（无直接证据不称物理关泵；防效归扩展）"]
```

**图 2-1 课题总体技术路线图（双出口解耦与必做实证版）**

### 2.5 实验方案与必做实机验证落实方案

#### 2.5.1 合成算法验证与外部效度限定（Tier 1）

- **数据基础与合成外部效度限定**：现阶段以多光谱公开数据集验证接入、波段降级与坐标流程；可控算法机制比较基于本地合成地块（96×32 m、0.1 m/px、8 条 4 m 往返航带，开发集 `100–107` 8 幅、留出集 `300–323` 24 幅严隔，高/低需求由独立随机子流组内等概率洗牌以防循环验证，详见附录 A.2）。**明确外部效度边界**：① **24 幅留出图系同一合成生成机制下的 24 次独立随机实现，不等同于 24 个独立真实稻田地块**；② 全部结果强制按**生成机制与参数族分组报告**（3 类需求–聚集情景 `indep`/`pos`/`neg` × 4 档异质非稻比例 `H0–H3` × 2/4/8 m 三尺度 × 跨模型动态算子族）；③ 通过 **T4 生成模型敏感性分析**（5% 像元翻转、2 m 误报圆、半格偏移、禁喷穿格、窄包络及斑块尺度/噪声扰动）检验结论稳健性；④ 衔接必做的 **1–2 块真实稻田形态相容性验证**校核非稻/残格比例；⑤ **合成结论严格限定为算法机制与仿真有效性，绝不外推至真实田间生物防效**。
- **双模式隔离执行与核心对照（详细公式、种子与红线见 SSOT `03_experiment.md` 及附录 A/B）**：
  1. **解析核验（T0）**：核对三路分流、跨块连通、`1 L/亩=15 L/ha` 与 $Q=0.09D_{\text{mu}}vW=0.006DvW$、二级 $L_1$ 平局裁决、短段刚体平移、模式 B 保护边界及往返两航带反例（5 组算例见附录 B.2）。
  2. **I1 强基线对照与四消融（T1 & T1-Ab）**：在 **`[模式 S｜合成零档隔离基准]`** 下（仅此模式适用固定预算上限 $V(P)\le B=0.08V_{\text{full}}$，全样本 24/24，禁称等液量比较），对比 `A0`（纯占比）、`A1_shared`（跨尺度单面积）、`A1_perscale`（逐尺度单面积强基线）与 `A2`（双门槛配置），依次检公平前置（$\overline{V(P)/B}\ge 0.90$、逐地块归一化差 $|\overline{\delta V}|\le 0.01$ 且 95% 区间 $\in\pm 0.02$）与 Bonferroni 联合上界（$\alpha_{\text{adj}}=0.025/3$：$\Delta H\le -2.0\text{ pp}$、$\Delta L_R<0$、$C\le 0$），并执行四项独立消融分别归因。在 **`[模式 A｜实际农艺预防基础档]`** 下（$B_{\text{agro}}=V_{\text{base}}+B_{\text{inc}}$，不套用 $0.08V_{\text{full}}$）单独辅验非零最低档包络下限、档间跃迁与硬禁喷 `0` 值不越界。
  3. **I2 响应失配评估、工作域识别与静态适配（T2 & T3 & T5）**：`I2-Dir` 固定 4 m 处方与 1 s 驻留/保护模板，对比 `B0`（无补偿）、`B1`（标称航向前瞻强基线）、`B2`（名义单情景搜索）与 `Ours`（同区间 `[0.75, 1.25]` s 多情景搜索，冻结 9 点 + $\alpha_{\text{zero}}=0.5$，计算采用精确冻结值），按开发集导出工程标准（4 项总体均值 Bonferroni 上界 $\alpha_{\text{adj}}=0.025/4$ + 第 5 项确定性跨情景规则，废旧 5:1，详见附录 A.3）评估增量，并在全 24 图执行必做 T5 跨模型压力测试（模式 B 惯性 + 启停不对称 + ±10% 变速 + 极端时延）与无绕行 5 层红线树（第 0 层不可交易 $U\le 35\%$ 逐方案分别判定，离线禁事后退避美化，失败留痕不剔除）。`I2-Stat` 相对未过滤 $D_{\text{plan}}$ 单列评估跳档频次、保护越界与稳流合规。
  4. **端云软件验收与离线审计（T6）**：执行 11 静/7 动故障注入（附录 B.3）与四类端云必选验收（耗时 $\le 120\text{ s}$/内存 $\le 2\text{ GiB}$、双浏览器同步 $\le 5\text{ s}$/冲突 100% 拒写、RGB 降级与未签认锁零 100%、L1 `.tif/.tfw ≤10 MB` 6 类故障必拒与 9 点坐标差 $\le 0.01\text{ m}$）。

#### 2.5.2 必做最低限度真实稻田与大疆系列实机验证方案（对齐 2027 年 3 月窗口）

现已确认**海南南京农业大学三亚研究院稻田可用（2027 年 3 月窗口）、大疆系列植保机可协调（飞手与账号一并协调）且空地清水试飞可进行**；田块具体位置/面积/标注许可、是否确为 T50、账号细项及空地审批待对接确认（不编造）。**大疆具体机型与官方导入链确认**列 2027 年 3 月前前置里程碑，表 2-2 三项列**必做实证**（防效归扩展）；T50 调研仅作候选预案，机型不同须重核导入格式、体积、重采样与包络。

**表 2-2 必做最低限度真实稻田与大疆系列实机验证标准及落实方案**

| 必做验证项 | 最低验收标准（兼容 15,000 元经费与 1 人工作量） | 落实状态、节点与待对接细项 |
| :--- | :--- | :--- |
| **① 三亚真田标注与形态校核** | 在**海南南京农业大学三亚研究院**获取 **1–2 块真田（面积待确认）**多光谱影像；结合农艺指导完成三级区块多边形或 **30–60 样点**标注，实测非稻/残格比例、校核 `H0–H3` 形态相容性并验 M1 全链（不宣称大样本泛化精度） | **已确认可用**：三亚研究院稻田、**2027 年 3 月窗口**；3 月前完公开管线，3 月实地标注；**待对接**：具体位置、面积与标注许可 |
| **② 实际大疆机型官方导入验证（T50 候选预案）** | **2027 年 3 月前锁具体机型**（非 T50 重核官方格式/体积/包络）；导出合规包（候选 T50 预案为未压缩 Float32 `.tif/.tfw ≤10 MB`、`L/亩` 附 `1 L/亩=15 L/ha`）经官方渠道导入 App；**判据**：无报错导入、落点与不喷区叠加、无 15 倍错位、留截图并按附录 B.3 复核重采样（无法定量导出标 `DEVICE_ADAPTATION_UNVERIFIED`） | **已确认可协调**：大疆系列机、飞手与账号一并协调；3 月前锁机型并备包，3 月实机核验；**待对接**：是否 T50、具体遥控器与账号 |
| **③ 空地清水试飞沉积过渡与联合禁喷区观测** | 合规**空地**由协调飞手执飞实际机型，用水敏纸阵列跨 1 条阶跃边界完成 **$\ge 3$ 次同条件清水飞行**，核查沉积过渡特征与 3 次极差（方向回投探索须 $\le 0.5\text{ m}$，仅验重复性），并验不喷区矢量+0 值联合配置下的禁喷区沉积与总量一致性；仅具可定位泵状态/流量等直接执行证据时核验物理停喷，否则仅报沉积、不认定零值物理关泵（附录 B.3） | **已确认可进行**：空地清水与大疆机/飞手协调；**2027 年 3 月窗口**主攻，延误设**第 9 月补测止损**；**待对接**：具体空地与飞行审批 |

- **到期止损与降级预案（硬约束）**：三项必做以 **2027 年 3 月窗口**主攻、**第 9 月**最终补测止损。若受天气、审批或机型重适配阻滞至第 9 月仍未完成，即触发降级：① 严禁宣称“完成实机作业验证”或“验证 0 值物理关泵”；② 证据封口于离线处方、跨模型仿真工作域与 GIS 合规；③ 论文单章交代未达标层级与外部效度，并于中期向导师组申请收缩题目聚焦“处方生成与离线仿真验证”。

#### 2.5.3 可行性分析

算法全开源，借 `MacBook Air`（可选实验室 `Windows` 电脑）与公开多光谱数据可在 2027 年 3 月前完成管线与导入预备，开发集 `100–107` 已通过 I1/I2 预检；M3 减重释放 2–3 周缓冲；三亚 2027 年 3 月田块、大疆系列机/飞手/账号及空地清水均已确认可用/可协调，量级与 15,000 元经费及 32 周（24 周压缩线）周期相容。

---

## 三、研究基础

### 3.1 研究工作积累与已有成绩

1. **文献实核与前置预检**：已完成 51 篇领域文献索引（含 12 张深读卡与 3 篇 OpenAlex 实核农艺空间聚集/边界文献，近 5 年 44 篇），完成存疑数值原件核查、2026 年文献与候选机型大疆 T50 官方链接核验（附录 C，机型不同须重核），并在开发集 `100–107` 跑通 I1 异质面积敏感性与 I2 往返反例预检。
2. **专业与工程基础**：具备 Python 编程基础与常用 GIS 软件使用能力，对 Web 前端开发与遥感监测原理有一定了解；与本课题遥感处方处理及轻量端云软件开发衔接，拟在实施中重点补强 GDAL/Rasterio 栅格处理、后端服务联调与自动化测试能力。
3. **已有科研实践**：暂无科研项目、学科竞赛、学术论文或软件著作权经历，拟以本课题作为系统科研与工程实践起点，按里程碑规范完成方法验证与学位论文撰写。

### 3.2 现有基础与已具备实验条件

1. **已具备及已确认可用/可协调条件**：计算端具 `MacBook Air`（可选实验室 `Windows` 电脑）；数据端具**多光谱公开数据集**，已确认**海南南京农业大学三亚研究院稻田可用（2027 年 3 月窗口）**；设备/场地端已确认**大疆系列植保机可协调（飞手与账号同协调）且空地清水可行**；农艺端确认恒浓度变液量、热点提档与**保留预防基础档**（`L/亩` 主单位附 `1 L/亩=15 L/ha`，禁喷 0 值与模式 S 严分）；软件全开源并完成候选 T50 预调研（附录 C.2）。
2. **待对接确认细项（2027 年 3 月前前置里程碑，零编造）**：三亚田块位置、面积与标注许可，实际机型是否 T50（非 T50 须重核导入格式、体积、重采样与包络），飞手/账号细项及空地审批；按 §2.5.2 推进并受第 9 月止损约束。

### 3.3 可能遇到的困难及解决措施

**表 3-1 潜在困难与拟采取的解决措施**

| 潜在困难与风险 | 拟采取的解决措施与止损退路 |
| :--- | :--- |
| **1. 农艺边界与 `neg` 情景退化** | 明确空间聚集仅作候选辅助依据、剂量映射属现阶段规则假设；模式 A 保留预防基础档兜底，`neg` 情景如实披露退化边界并内置关闭提档开关[28]。 |
| **2. I1 强基线增量或双模式误读** | 不以双门槛优于 `A1_perscale` 为主张，以一体化保护/预算/包络与四项独立消融证明增量；严格隔离模式 S（$0.08V_{\text{full}}$）与模式 A（预防基础档），严禁混用。 |
| **3. I2 跨模型失配或未过工程标准** | 绝不事后改界值或靠离线退避美化主表；未达标即退回 `B1`+约束模板+退避协议，以 5 层红线树标定有效工作域与阻断域，且不称仿真为实机提升。 |
| **4. 最终大疆机型非 T50 或 3 月窗口受阻延误** | 2027 年 3 月前先锁具体大疆机型，非 T50 即重核官方导入链与包络；若 3 月窗口遇天气/审批受阻转夏秋补测，第 9 月止损未完成则封口离线仿真与文件合规并申请收缩题目；3 次极差 $>0.5\text{ m}$ 取消方向回投。 |
| **5. 粗步长过杀、未复核超期或工期吃紧** | 凡 $g>\min(W/2,2\text{ m})$ 入降级门控阻断；未复核须 24 h 内且起飞前（先到为准）签认兜底（混合残格禁整格施用基础档），任何变更放行前必复验预算/流量/硬禁喷约束；Android/弱网列选做，留 24 周压缩线。 |

---

## 四、研究计划和进度

按单人 32 周（8 个月）主线推进，第 9 月设必做实机验证最终止损检查点，第 9–12 个月完成论文送审定稿与可选扩展（另备保留必做跨模型测试的 24 周压缩预案），见表 4-1。

**表 4-1 研究计划与阶段进度表（含必做实证里程碑与止损点）**

| 研究阶段 | 时间 | 主要工作任务 | 里程碑/止损点 |
| :--- | :--- | :--- | :--- |
| **阶段一：环境与 MVP** | 第 1 月（2026.12–2027.01） | 锁 `MacBook Air` 环境；建 CLI 最小原型，跑通双模式、$Q=0.09D_{\text{mu}}vW$、往返反例与独立回读 | 跑通 CLI 最小流程与 T0 |
| **阶段二：公开管线与导入预备** | 第 2 月（2027.01–02，**3 月前**） | 公开数据跑通 M1 五步与复核；**确认具体大疆机型（非 T50 重核导入链）**，借 CLI 备公开/标准阶跃 L1 导入包；对接三亚田块、飞手、账号与空地审批 | M1 可复跑；锁实际机型并备齐 L1 包 |
| **阶段三：三亚窗口实证** | 第 3 月（**2027 年 3 月窗口**） | **集中执行必做三项**：① 三亚研究院 1–2 块真田（面积待确认）多光谱采集与标注；② 实际大疆机型导入验证（T50 候选预案）；③ 空地 ≥3 次清水过渡带、联合禁喷区观测与总量核查 | 产出标注、导入记录与清水沉积数据（缺直接证据不认物理关泵） |
| **阶段四：I1 重构与冻结** | 第 4 月（2027.04） | 锚定三亚真田比例，完成四基线、三情景、模式 S 预算上限、四消融与模式 A 辅验（仅 `100–107` 调参） | 冻结 I1 规则与参数，双模式零混用 |
| **阶段五：I2 与审计定型** | 第 5 月（2027.05） | 实现 `I2-Dir`（跨模型 + 5 层红线）、`I2-Stat` 与隔离审计器并过 T0 及 11 静/7 动故障 | **冻结 I2 参数与红线** |
| **阶段六：端云与真田复核** | 第 6 月（2027.06） | 搭单主机后端、响应式 Web GIS 与 L1 门控；过 T6 四类验收并复核 3 月真田形态与导入重采样 | 冻结端云原型与定量复核记录 |
| **阶段七：留出批量与初稿** | 第 7–8 月（2027.07–08） | 第 7 月**解封 `300–323`** 一次运行 T1–T5（可选实验室 `Windows`）；第 8 月汇总仿真与实测写初稿 | 输出分组仿真表、工作域与论文初稿 |
| **阶段八：止损与定稿** | 第 9–12 月 | **第 9 月补测止损点**（延误项逾期触发口径收缩与中期评估）；定稿答辩，余量做防效/Android 轻壳等扩展 | 送审定稿、归档复现资料与答辩 |

---

## 五、预期研究成果

1. **专业硕士学位论文 1 篇（毕业成果核心要求）**：完成《基于水稻病害监测的无人机施药处方生成与作业技术》学位论文并通过送审与答辩（毕业成果要求仅学位论文，不虚设期刊、软著或专利硬性要求）。
2. **开源端云软件原型与可复现试验档案 1 套（论文工程支撑材料）**：覆盖 M1 轻量识别与分级复核、I1 一体化处方聚合、I2 响应失配评估/工作域识别与静态适配、L1 门控交付（候选 T50 `.tif/.tfw ≤10 MB` 预案，按实际机型复核、`L/亩` 主单位）、隔离回读审计器及实证试验档案。

---

## 六、研究经费预算与来源

本课题零机载硬件改装、核心软件全开源，研究经费总额 15,000 元，由课题组经费支持，与必做最低限度真实田块采集及 ≥3 次清水试飞量级相容，明细见表 6-1。

**表 6-1 研究经费预算框架表**

| 序号 | 预算科目 | 用途说明 | 金额（元） |
| :--- | :--- | :--- | ---: |
| 1 | 计算与开发支撑费 | 个人 `MacBook Air` 与实验室 `Windows` 电脑环境维护、局域网与存储介质（零商业 GIS 费用） | 2000 |
| 2 | 数据与测试耗材费 | 公开数据整理、三亚 1–2 块真实稻田采集及空地 ≥3 次清水试飞耗材（水敏纸、标定具等） | 5000 |
| 3 | 文献与论文印制费 | 文献检索查新、学术资料获取及学位论文排版印制装订费 | 5000 |
| 4 | 调研与协作差旅费 | 稻区农技调研、三亚真田采样及大疆系列实飞协作差旅费 | 3000 |
| **合计** | — | — | **15000** |

**经费来源**：课题组经费（与自选工程应用课题一致，由课题组提供 15,000 元经费支持；其中田间采集与实飞协作相关耗材及差旅按落实节点列支）。

---

## 七、文献综述

植保无人机精准变量施药融合低空遥感感知、地理信息决策、机电流量控制与农艺评估，是航空植保的重要演进方向[5,7,8]。随着我国农业无人机规模化普及，水稻飞防正加速由粗放均量向按需变量转型[1,6]。本章围绕三大模块系统评述国内外研究进展与证据边界。

### 7.1 水稻健康遥感监测与轻量大类分类研究进展

低空无人机多光谱与可见光遥感广泛用于稻田胁迫制图[10,21]。Wang 等[10]梳理 373 篇水稻遥感文献指出红边与近红外对叶绿素衰减敏感，但大田泛化受光照、生育期与多胁迫并发制约；曹英丽等[21]与 Xu 等[12]均指出多数监测研究止于病级判别、缺乏向变量装备的作业衔接。

既有路线分为“单病精分”与“大类轻量制图”。单病精分多依托受控试验：Liang 等[13]基于辽宁两年单品种人工诱病叶瘟（1,801 个感兴趣区 ROI、14 维特征）分级，在 181 条留出集上三路深度融合与单一 RF 均答对 179/181（总体精度 OA 98.90%），5×5 分组交叉验证单 RF（99.63%）略高于 RF–梯度提升决策树（GBDT）等权融合（99.33%）；张占峰等[33]以 NDRE/NDVI/RVI 轻量集成获稻瘟病分级 91.18% 准确率与 90.67% F1；Yuan 等[34]借星机辐射匹配输出白叶枯病三级图。但 Eeckhout 等[9]审查 117 篇可分类无人机病虫害 AI 论文发现，57 篇仅作同田同日切分、仅 13 篇设独立测试集，单田高分难代表跨田稳健性。

多异常混发稻田中，Li 等[11]基于韩国 400 小区（8 cm 地面采样距离 GSD）多光谱影像分割 5 类冠层，增强组 mIoU 仅 62.88%（稻瘟病交并比 IoU 60.87%），暴露光谱混叠与非病异常误喷风险。相比之下，Aziz 等[22]以植被指数自然断点划分“健康/受害/非稻”三类（NDREI 901.22 m² vs NDVI 963.18 m²，差 6.88%）；Zhang 等[35]结合高低空复拍在平坦足球场测得定位均值误差 13.2 cm、稻田单图航摄飞行时间 4.00 s/亩。可见本课题前端采用“双源非稻硬禁喷 + 轻量大类二分 + 分级人工复核”更具工程可行性[9,11,22]，并保留后续扩展监督模型的接口[13,34]。

### 7.2 施药处方生成与作业执行适配研究进展

综合张智凯等[2]、Taseer 与 Han[36]及 Delavarpour 等[3]综述，变量施药分图基离线与机载在线两类；受载荷与风场制约（早期在线视觉支持向量机 SVM 单帧耗时 0.116 s[23]），水稻实践普遍走图基离线路线[4,7,13,14]。

**（1）空间网格聚合、农艺聚集边界与装备粒度匹配**

Huang 等[37]用 0.5×0.5 m 棋盘格与 0–0.25 覆盖率阈值比较先拼后分与先分后拼（OA 0.9096 vs 0.9074）；Nikolić 等[19]在玉米田（最大似然分类 MLC >1%）表明细化单元可将计划面积由 14.59% 降至 4.48%，但仅属静态面积估算；Chen 等[38]地面喷杆 0.5×0.2 m 处方节药 48.7%，凸显地面单喷头与多旋翼整机幅宽的粒度鸿沟。多档无人机方面，Li 等[24]对棉花黄萎病按 5×5 m 格取病情均值，Joy 等[25]对甜菜杂草取覆盖率阈值，Liang 等[13]选 16×32 m 输出 30 格叶瘟处方但未披露混合格公式。两类标量统计在像元取值与频数固定、仅重排位置时结果不变，无法分辨连片斑块与孤立噪点。植物流行病学中，Guo 等[26]在中国 6 块稻田检出稻瘟病 5–10 m 局域空间自相关；Savary 等[27]以 $C(\alpha)$ 与 $\beta$-二项参数 $\theta$ 证实农户稻田纹枯病强聚集并近邻接触扩展；Yang[28]警示定点变量杀菌仅适空间较稳定病害，快速空传病害宜均喷。三项证据共同划定边界：田间空间聚集支撑抗噪优先但不推导特定剂量映射。张宋超团队[7]与 Zhang 等[17]进一步指出网格尺度须受斑块、定位、时延与喷幅四重约束，并引入最短斑块与驻留平滑。

**（2）农艺剂量映射与防漏防保守规则**

Garcia-Ruiz 等[39]验证“恒浓度变液量”可在葡萄园减铜 33%–44%（当季未发病故不推防效）。水稻案例中，韦孟堂[40]分组边界交叠且制剂/稀释液计量衔接不完整；Krishna 等[41]结合 DJI T20 给出 10–20 L/ha 区间但未披露可复算指数—剂量映射式；郭朝贺等[4]取疏密与胁迫较大值联动 T20（病虫害节药报可达 20%，原文未披露传输通道）；Guo 等[14]按连片稗草计数 >10% 提全量指导 T50（原文总量与面积倍率未交代故不引其存疑数），并发现 50%–70% 低档水敏纸均匀性明显劣于 85% 档，提示须解耦原目标与稳流包络。

**（3）流量换算、闭源接口、响应失配与气象退避**

温鑫伟等[29]给出 $Q=60MWv$，折合即 $Q=0.006DvW=0.09D_{\text{mu}}vW$（`1 L/亩=15 L/ha`）。商用接口上，[14]、Chen 等[42]（玉米田 DJI T60，70% 档变异系数 CV 8.2%，未披露通道）与 Zhang 等[43]（ArcGIS Pro 向 T50 共享棉花处方）均依赖商业 GIS，Zhao 等[44]则打通开源 QGIS 至地面喷杆。动态滞后上，漆海霞等[45]在 2 m/s 推断解析执行 <0.3 s、2.2 m 趋稳；Wen 等[46]未加比例—积分—微分控制（PID）滞后约 300 ms；预印本 Masoudi 等[15]（截至核查日未见正式同行评议版，原文总均误与 RMSE 存在矛盾故不引）实飞测得泵稳定 2.75 s 且位置主效应显著（$p=0.001$）。前馈方面，Dong 等[47]将地面条带机边界偏移由 0.69 缩至 0.29 m；Wang 等[16]在改装脉宽调制（PWM）阀上按 0.97 s 前瞻 4.85 m，使日志滞后由 3.87 缩至 0.32 m、非零 SA 达 91.56%–97.32%；Zhang 等[17]归纳一阶惯性加纯滞后框架。气象外推上，Fang 等[30]借计算流体力学（CFD）证实强迎风偏移可与无风滞后反向，Zhu 等[48]、Li 等[49]与 Huang 等[50]揭示尾流漂移与雾滴谱对真实沉积的影响，表明离线评估不可替代气象防漂移。

### 7.3 系统集成与分层评估研究进展

综合 Jiao 等[51]、Ye 等[8]与 Wang 等[5]综述，智能施药核心瓶颈在于感知、决策、执行与反馈弱耦合，不可将“执行器控制闭环”混同为“施药质量闭环”[5]。既有实现分三类：单片机嵌入式方案（如[29]地面站 10–45 ms 通信响应，原文表 1–2 存在 10 倍印刷错位故不引室内均误；[46]50 ms 霍尔反馈仿真）；树莓派外挂泵阀解耦方案（[18]稻田 1 m/s 测得 0.88 m 入区偏差与 0 档覆盖 8.96%–16.69%；[31]空地靶向指数 0.871–0.988 但目标区单纸覆盖跨 0.03%–77.46%）；软件定义路径（[20]开源 AgriMapper 缺复核互锁与独立审计；[14]受困多商业 GIS 中转）。

评估范式上，依据[7,8]本课题严分文件合规、离线仿真评估、必做实机导入与清水过渡带实测、以及扩展田间防效四层级。徐广春等[1]测得稻田冠层风速 0–5.4 m/s，印证微气象显著影响沉积；Poss 等[32]借全球导航卫星系统（GNSS）轨迹台架复现（整行流量 RMSE 7.2%–7.7%）警示整行总量易掩盖单格错位。据此，本课题以隔离回读审计器穿透总量表象，并与必做实际大疆机型导入（候选 T50 链预案）及空地 ≥3 次清水过渡带实测形成互补。

### 7.4 文献评述与研究启示

综上，立足单人专硕周期与 15,000 元经费约束，本课题提炼三点启示：① 前端须轻量大类二分并严分“确定禁喷”与“信息不足待复核”，以时限与签认兜底兼顾农艺防漏防与误喷控制；② 中游须放弃不切实际的算法过载，将 I1 聚焦不规则有效面积下的保护/预算/流量一体化并严格隔离双模式预算，将 I2 立足闭源接口现实聚焦响应失配评估、安全工作域识别与静态适配；③ 下游须以减重端云业务流程与隔离审计替代商业 GIS，并依托三亚窗口落实真实稻田标注、实际大疆机型导入（候选 T50 链预案）与空地清水过渡带验证，确保题目与证据严格相称。

---

## 八、参考文献

[1] 徐广春, 徐鹿, 石伟山, 等. 植保无人机施药防治水稻病虫害的研究进展[J]. 江苏农业科学, 2023, 51(7): 1-7. DOI: 10.15889/j.issn.1002-1302.2023.07.001.

[2] 张智凯, 管寿青, 滕利, 等. 基于变量依据与实现方式的变量施药技术研究现状与展望[J]. 农业装备与车辆工程, 2025, 63(10): 27-33. DOI: 10.3969/j.issn.1673-3142.2025.10.004.

[3] DELAVARPOUR N, KOPARAN C, ZHANG Y, et al. A review of the current unmanned aerial vehicle sprayer applications in precision agriculture[J]. Journal of the ASABE, 2023, 66(3): 703-721. DOI: 10.13031/ja.15128.

[4] 郭朝贺, 陈枫, 李海东. 基于低空遥感监测的无人机变量植保策略与技术应用分析[J]. 江苏农机化, 2023(5): 7-12. DOI: 10.16271/j.cnki.jsnjh.2023.05.003.

[5] WANG G, JIA W, GUO J, et al. Technological evolution and system integration of intelligent agricultural spraying equipment: a review[J]. Agronomy, 2026, 16(18): 1777. DOI: 10.3390/agronomy16181777.

[6] 兰玉彬, 卞志豪, 秦英栋, 等. 中国农业无人机多场景应用现状与展望[J]. 农业工程学报, 2026, 42(13): 57-72. DOI: 10.11975/j.issn.1002-6819.202510102.

[7] ZHANG S, ZHANG H, ZHOU Q, et al. Variable-rate spraying by plant protection UAVs: a full-chain review of remote sensing retrieval, prescription map generation, execution control, and efficacy evaluation[J]. Drones, 2026, 10(12): 898. DOI: 10.3390/drones10120898.

[8] YE K, HU G, TONG Z, et al. Key intelligent pesticide prescription spraying technologies for the control of pests, diseases, and weeds: a review[J]. Agriculture, 2025, 15(1): 81. DOI: 10.3390/agriculture15010081.

[9] EECKHOUT E, SPANOGHE P, MAES W H. AI-based UAV pest and disease detection: time for a reset?[J]. Trends in Plant Science, 2026, 31(11): 1430-1445. DOI: 10.1016/j.tplants.2026.05.015.

[10] WANG Z, DARVISHZADEH R, NELSON A. Remote sensing-based rice stress and health assessment: current and future perspectives[J]. International Journal of Remote Sensing, 2026, 47(4): 1759-1808. DOI: 10.1080/01431161.2026.2612851.

[11] LI Y, DANG L M, WANG H, et al. Transformer-based detection of abnormal rice growth using drone-based multispectral imaging[J]. Computers and Electronics in Agriculture, 2025, 239: 111055. DOI: 10.1016/j.compag.2025.111055.

[12] XU Z, YU Y, HAN L, et al. Intelligent monitoring of diseases and insect pests in rice and wheat: a review of multimodal data fusion and early warning systems[J]. Agriculture, 2026, 16(18): 2001. DOI: 10.3390/agriculture16182001.

[13] LIANG X, SONG Q, LIAN H, et al. UAV multispectral remote sensing for rice leaf blast severity grading using an improved 1DCNN-Transformer ensemble model[J]. Plants, 2026, 15(18): 2854. DOI: 10.3390/plants15182854.

[14] GUO Z, CAI D, BAI J, et al. Intelligent rice field weed control in precision agriculture: from weed recognition to variable rate spraying[J]. Agronomy, 2024, 14(8): 1702. DOI: 10.3390/agronomy14081702.

[15] MASOUDI H, POORDELPHI ZADEH A. Development and field evaluation of a map-based variable-rate spraying system for agricultural UAVs[EB/OL]. SSRN, 2026-08-24[2026-12-23]. https://doi.org/10.2139/ssrn.7344497. （预印本，截至核查日尚未查见正式同行评议期刊版）

[16] WANG Z, WEN S, LAN Y, et al. Variable-rate spray system for unmanned aerial applications using lag compensation algorithm and pulse width modulation spray technology[J]. Journal of Agricultural Engineering, 2024, 55(1): 39-52. DOI: 10.4081/jae.2023.1547.

[17] ZHANG L, WANG Y, XUE X, et al. UAV remote sensing-driven precision variable management in cotton: technological framework, applications, and research outlook[J]. Computers and Electronics in Agriculture, 2026, 243: 111426. DOI: 10.1016/j.compag.2026.111426.

[18] LYU Y, YU S H, LEE C G, et al. Performance evaluation of a UAV-based graded precision spraying system: analysis of spray accuracy, response errors, and field efficacy[J]. Agriculture, 2025, 15(19): 2070. DOI: 10.3390/agriculture15192070.

[19] NIKOLIĆ N, MATTIVI P, PAPPALARDO S E, et al. From detection to action: creating operational prescription maps for weed management using low-cost UAVs[J]. Italian Journal of Agronomy, 2025, 20(3): 100047. DOI: 10.1016/j.ijagro.2025.100047.

[20] ZHANG Y, LI H, WANG H, et al. AgriMapper: semi-automated prescription mapping WebUI fusing aerial multi-spectral imagery and ground sampling[J]. Ecological Informatics, 2026, 100: 104128. DOI: 10.1016/j.ecoinf.2026.104128.

[21] 曹英丽, 张弘泽, 郭福旭, 等. 基于无人机遥感的农作物病害监测研究进展[J]. 沈阳农业大学学报, 2024, 55(5): 616-628. DOI: 10.3969/j.issn.1000-1700.2024.05.012.

[22] AZIZ N H, NARASHID R H, RAZAK T R, et al. Utilizing spectral indices on UAV multispectral images for paddy healthiness detection: a case study in Perlis, Malaysia[C]//E3S Web of Conferences. EDP Sciences, 2024, 557: 03005. DOI: 10.1051/e3sconf/202455703005.

[23] WANG L, LAN Y, YUE X, et al. Vision-based adaptive variable rate spraying approach for unmanned aerial vehicles[J]. International Journal of Agricultural and Biological Engineering, 2019, 12(3): 18-26. DOI: 10.25165/j.ijabe.20191203.4358.

[24] LI X, LIANG Z, YANG G, et al. Assessing the severity of Verticillium wilt in cotton fields and constructing pesticide application prescription maps using unmanned aerial vehicle (UAV) multispectral images[J]. Drones, 2024, 8(5): 176. DOI: 10.3390/drones8050176.

[25] JOY J, KELVIN B, HOWATT K, et al. Edge-deployable segmentation and prescription mapping of post-emergence weeds in sugar beet crops for UAV-based precision spraying[J]. Journal of Agriculture and Food Research, 2025, 24: 102422. DOI: 10.1016/j.jafr.2025.102422.

[26] GUO F, CHEN X, LU M, et al. Spatial analysis of rice blast in China at three different scales[J]. Phytopathology, 2018, 108(11): 1276-1286. DOI: 10.1094/PHYTO-01-18-0006-R.

[27] SAVARY S, CASTILLA N P, WILLOCQUET L. Analysis of the spatiotemporal structure of rice sheath blight epidemics in a farmer's field[J]. Plant Pathology, 2001, 50(1): 53-68. DOI: 10.1046/j.1365-3059.2001.00531.x.

[28] YANG C. Remote sensing and precision agriculture technologies for crop disease detection and management with a practical application example[J]. Engineering, 2020, 6(5): 528-532. DOI: 10.1016/j.eng.2019.10.015.

[29] 温鑫伟, 马玮, 余科松, 等. 植保无人机实时变量喷洒控制系统设计与试验[J]. 农机化研究, 2024(1): 90-95. DOI: 10.13427/j.cnki.njyi.2024.01.043.

[30] FANG S, RU Y, WANG N, et al. Precision droplet deposition control in helicopter spraying: a novel valve-switch timing method accounting for headwind effects[J]. Computers and Electronics in Agriculture, 2026, 248: 111763. DOI: 10.1016/j.compag.2026.111763.

[31] WANG P, SAIFUL HANIF A, YU S H, et al. Development of an autonomous drone spraying control system based on the coefficient of variation of spray distribution[J]. Computers and Electronics in Agriculture, 2024, 227: 109529. DOI: 10.1016/j.compag.2024.109529.

[32] POSS B, SHARIPOV G M, TSOULIAS N, et al. A novel test methodology for evaluating prescription-map-based ISOBUS variable rate sprayers in viticulture[J]. Computers and Electronics in Agriculture, 2026, 253: 112209. DOI: 10.1016/j.compag.2026.112209.

[33] 张占峰, 陈科瑞, 李芳宇, 等. 无人机多光谱遥感监测稻瘟病的分级诊断模型研究[J]. 农业与技术, 2026, 46(4): 71-77. DOI: 10.19754/j.nyyjs.20260430013.

[34] YUAN L, YU Q, XIANG L, et al. Integrating UAV and high-resolution satellite remote sensing for multi-scale rice disease monitoring[J]. Computers and Electronics in Agriculture, 2025, 234: 110287. DOI: 10.1016/j.compag.2025.110287.

[35] ZHANG Q, LUO X, HU L, et al. Method and experiments for acquiring high spatial resolution images of abnormal rice canopy by autonomous unmanned aerial vehicle field inspection[J]. Agronomy, 2023, 13(11): 2731. DOI: 10.3390/agronomy13112731.

[36] TASEER A, HAN X. Advancements in variable rate spraying for precise spray requirements in precision agriculture using unmanned aerial spraying systems: a review[J]. Computers and Electronics in Agriculture, 2024, 219: 108841. DOI: 10.1016/j.compag.2024.108841.

[37] HUANG H, DENG J, LAN Y, et al. Accurate weed mapping and prescription map generation based on fully convolutional networks using UAV imagery[J]. Sensors, 2018, 18(10): 3299. DOI: 10.3390/s18103299.

[38] CHEN T, WANG J, GUO Z, et al. Optimization and evaluation of weed control performance in variable-rate patch spraying in field: small-scale prescription operation[J]. Artificial Intelligence in Agriculture, 2026, 16(2): 1133-1144. DOI: 10.1016/j.aiia.2026.03.012.

[39] GARCIA-RUIZ F, CAMPOS J, LLOP-CASAMADA J, et al. Assessment of map based variable rate strategies for copper reduction in hedge vineyards[J]. Computers and Electronics in Agriculture, 2023, 207: 107753. DOI: 10.1016/j.compag.2023.107753.

[40] 韦孟堂. 无人机变量喷药技术在防治水稻稻瘟病中的应用[J]. 农业工程技术, 2023, 43(5): 39-40. DOI: 10.16815/j.cnki.11-5436/s.2023.05.011.

[41] KRISHNA U, REDDY S P, PALKURU M. Integration of UAV remote sensing and variable-rate spraying in efficient rice blast control[J]. Journal of Experimental Agriculture International, 2025, 47(10): 109-118. DOI: 10.9734/jeai/2025/v47i103796.

[42] CHEN X, ZHANG H, LIU X, et al. Research on accurate weed identification and a variable application method in maize fields based on an improved YOLOv11n model[J]. Agriculture, 2025, 15(23): 2456. DOI: 10.3390/agriculture15232456.

[43] ZHANG T, DU X, WANG Y, et al. UAV-based phenotyping estimation for precision variable-rate application of growth regulator in cotton production[J]. Field Crops Research, 2026, 346: 110605. DOI: 10.1016/j.fcr.2026.110605.

[44] ZHAO M, ZHAO X, WANG N, et al. Design and experiment of prescription variable-rate spray control system for boom sprayer[J]. Agriculture Communications, 2026, 4(2): 100141. DOI: 10.1016/j.agrcom.2026.100141.

[45] 漆海霞, 周靖康, 李承杰, 等. 基于网络RTK的离心式无人机变量施药可行性初探[J]. 农业工程学报, 2021, 37(9): 81-89. DOI: 10.11975/j.issn.1002-6819.2021.09.010.

[46] WEN S, ZHANG Q, DENG J, et al. Design and experiment of a variable spray system for unmanned aerial vehicles based on PID and PWM control[J]. Applied Sciences, 2018, 8(12): 2482. DOI: 10.3390/app8122482.

[47] DONG X, SUN Y, LI Y, et al. Design and experiment of a prescription-map-based variable-rate spraying system for soybean-maize strip intercropping[J]. Agriculture, 2026, 16(16): 1784. DOI: 10.3390/agriculture16161784.

[48] ZHU H, ZHANG W, SUN J. Wake-mediated spray transport and canopy delivery in agricultural UAV spraying: a mechanistic review[J]. Computers and Electronics in Agriculture, 2026, 254: 112513. DOI: 10.1016/j.compag.2026.112513.

[49] LI X, ZHAO F, LI S, et al. Decoding spray drift from unmanned aerial spraying systems: from prediction to decision with threshold insights and mitigation strategies[J]. Computers and Electronics in Agriculture, 2026, 255: 112541. DOI: 10.1016/j.compag.2026.112541.

[50] HUANG Z, WANG C, WONGSUK S, et al. Field evaluation of a six-rotor unmanned agricultural aerial sprayer: effects of application parameters on spray deposition and control efficacy against rice planthopper[J]. Pest Management Science, 2023, 79(11): 4664-4678. DOI: 10.1002/ps.7666.

[51] JIAO Y, SUN Z, JIN Y, et al. Current status and future prospects of key technologies in variable-rate spray[J]. Agriculture, 2025, 15(20): 2111. DOI: 10.3390/agriculture15202111.
