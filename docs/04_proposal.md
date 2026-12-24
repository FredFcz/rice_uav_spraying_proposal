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

水稻是我国核心口粮作物，稳产高产关乎粮食安全。南方及长江中下游稻区生育期温湿度高，稻瘟病、纹枯病、白叶枯病与害虫易同期并发，防控滞后将致显著减产[1]。随着集约化种植推进与农村劳动力趋紧，稻田植保精准化成为绿色稳产的迫切需求。

传统地面机械在湿软水田通行受阻，全田均匀恒量施药忽视病害空间异质性[2,3]，易降低药液附着率、推高成本并加剧退水污染[4,5]。多旋翼植保无人机地形适应强、雾化灵活，已在水稻统防统治中规模化应用[1,6]。结合低空遥感、人工复核与空间聚集特征开展精准变量施药（Variable-Rate Spraying, VRS），在病害热点区按需提档、健康稻田保留预防基础档、非稻与硬禁喷区保持 0 值停喷[7,8]，为兼顾防效与减量提供了可行路径。

当前遥感监测向变量作业转化仍存三层断层。上游偏重受控单病精分[9,10]，多异常混发田块易将倒伏、缺株等非病害干扰误赋药量[11,12]；中游聚合多采均值或标量占比阈值，难以区分同占比下的连片病斑与离散噪点，缺少面向不规则有效面积的保护分区、预算分配与流量约束一体化建模[7,13,14]，高速往返执行时延亦会诱发边界错位[15-17]；下游大疆系列等商用闭源植保机第三方接口止于文件级静态导入，尚无逐航段逗号分隔值（CSV）、移动端开发套件（MSDK）或负载开发套件（PSDK）喷洒泵控官方通道，既有实践多依赖商业地理信息系统（GIS）接力或硬件改装[13,14,18]，制约了低门槛落地[5,19,20]。

立足专硕工程应用定位，本课题以南方稻区多病并发“恒浓度变液量”作业为适应背景，将田间验证与农艺参数设定收窄为**“一种主要水稻病害 + 一种符合登记标签药剂”**的典型案例（主要病害具体种类待 2027 年 3 月前与导师组确认）。课题在零改装与零商业 GIS 条件下，前端构建大类轻量识别与分级复核底座，核心攻关两项可计算、可证伪方法与轻量端云流程，并分阶段落实三亚真田标注、实际大疆机型官方导入与空地清水过渡带实机验证。

### 1.3 国内外研究现状与核心缺口凝练

国内外研究围绕遥感感知、处方转化与执行评估三环节展开[5,7,8]（详述见第七章），暴露三大缺口：

1. **上游重受控单病、轻混发复核隔离**：既有单病分级多依赖受控试验[10,13,21]，跨田独立测试稀缺[9]；真实混发稻田光谱混叠明显（5 类分割平均交并比 mIoU 仅 62.88%[11]），而单随机森林（RF）或植被指数自然断点（归一化植被指数 NDVI、红边归一化植被指数 NDREI）具备较强工程性价比[13,22]，提示前端宜采用轻量大类二分并强化人工复核隔离[11,12]。
2. **中游一体化约束聚合与闭源适配缺位**：受载荷与算力限制（早期在线视觉单帧 0.116 s[23]），稻田实践普遍走图基离线路线[4,7,13,14]。但标量均值[24]与占比阈值[19,25]对空间重排不敏感；植物流行病学证实稻瘟病具 5–10 m 空间自相关[26]、纹枯病呈强聚集近邻扩展[27]，同时提示快速空传病害宜均喷[28]，表明空间聚集宜作抗噪优先与紧预算分配的辅助依据。既有实践缺不规则有效面积三路分流、可复算预算分配与 $Q=0.006DvW$ 稳流一体化求解[4,14,29]。执行侧，高速滞后诱发入口错位[15,18]，前瞻补偿多依赖改阀且未计零区[16,17]，强迎风还可令偏移反向[30]；在闭源机仅支持静态导入下，亟须解耦离线失配评估与无方向静态适配。
3. **下游缺零商业 GIS 流程与局部核查**：现有落地多依赖商业软件中转[14]或止步离线制图[13,20]，外挂树莓派改装成本高且限速 1 m/s[18,31]，整行总量统计易掩盖单格局部错位[32]。构建轻量端云流程、隔离回读审计器并衔接真田与空地清水验证，具有明确应用价值。

---

## 二、课题研究方案

### 2.1 研究目标与双模式预算口径

立足单人 6–12 个月、15,000 元经费、零改装及闭源机接口边界，课题**总体目标**为：面向水稻“恒浓度变液量”精准变量施药（以“一种主要病害 + 一种符合登记标签药剂”为田间案例），攻关不规则有效面积预算约束一体化处方聚合与闭源边界下的响应失配评估/静态适配，交付零商业 GIS 端云流程原型，并分阶段完成三亚真田标注、实际大疆机型官方导入与空地清水过渡带验证。分解为四项子目标：

1. **轻量识别与分级复核（M1）**：实现多光谱/红绿蓝可见光（RGB）适配、双源硬禁喷并集、大类二分与乐观锁复核状态机，明确区分确定禁喷与待复核区。
2. **两项核心方法（M2）**：**I1** 构建不规则有效面积保护分区、预算分配与流量约束一体化可复算聚合方法；**I2** 构建闭源边界下的响应失配评估、给定模型与参数范围内的仿真候选工作域识别（`I2-Dir`）与无方向静态适配（`I2-Stat`）双轨框架。
3. **减重端云与隔离审计（M3）**：单主机后端 + 响应式 Web GIS + 隔离审计器替代商业 GIS（Android 轻壳与弱网续传为可选），贯通软件业务闭环与文件级（L1）合规交付（直连 L2 默认禁用）。
4. **分阶段真田与实机验证**：3 月前锁定实际大疆机型（T50 为候选预案）与目标病害；3 月窗口完成三亚真田标注与预验证；6 月系统冻结后用最终版本完成正式官方导入与确认性清水飞行（第 9 月设补测止损，防效归扩展）。

> **双模式预算口径**：**模式 S（Tier 1 合成算法隔离基准，已冻结）**沿用精确档位 `0 / 10 / 20 L/ha`（显示 `0 / 约 0.67 / 约 1.33 L/亩`）与固定预算上限 $B = 0.08 V_{\text{full}}$，不引入农艺基础档兜底。**模式 A（实际农艺预防基础档，应用默认）**健康有效区保留非零预防基础档 $D_{\text{base}} > 0$；当示例档位取 $D_{\text{base}}/D_{\max}=0.5$ 时，全有效区基础液量 $V_{\text{base}}$ 约占 $0.5 V_{\text{full}}$（属当前档位示例而非通用固定比例）。模式 A 不适用 $0.08 V_{\text{full}}$，总预算记为 $B_{\text{agro}} = V_{\text{base}} + B_{\text{inc}}$，确定硬禁喷区保持 0 值。

表 2-1 列出各层目标与前人参照（核查存疑数值[15]总均误/均方根误差 RMSE、[14]总量/节药率、[29]室内均误均剔除）；详细判据、红线树与算例见配套[技术附录](appendix.md)及[实验方案](03_experiment.md)。

**表 2-1 本课题研究目标与代表性前人工作对比表**

| 证据层级 | 前人代表参照 | 本课题核心目标与验证口径 |
| :--- | :--- | :--- |
| **M1 识别与复核** | Aziz 等[22]（差 6.88%）；Li 等[11]5 类 mIoU 62.88% | RGB 降级合规 100%、非法计算 0；硬禁喷/拒喷值为 0；待复核执行 24 h 内且起飞前（先到为准）复核或签认兜底，放行前复验预算与约束；缺真值不报实景精度 |
| **I1 一体化聚合** | Liang 等[13]30 格；Nikolić 等[19]最大似然分类（MLC）；[26-28]；Guo 等[14] | 唯一分流 100%、包络越界 0；建立可复算整数规划与单位液量优先评分贪心并核查精确差距；`[模式 S]` $B=0.08V_{\text{full}}$ 全样本 24/24 对照 `A0/A1_shared/A1_perscale/A2/A2-Opt` 与四消融；`[模式 A]` 辅验基础档与禁喷 0 值分离 |
| **I2 失配评估与适配** | Wang 等[16]改阀滞后 3.87→0.32 m、SA 91.56%–97.32%；Zhang 等[17] | `I2-Dir` CSV 仅离线评估与审计，按冻结工程标准与全 24 图跨模型测试（5 层红线含 $U\le 35\%$）识别给定模型与参数范围内的仿真候选工作域；`I2-Stat` 单列评估跳档、保护与稳流 |
| **M3 端云与审计** | Zhang 等[20]WebUI；Guo 等[14]商业 GIS；Poss 等[32]RMSE 7.2%–7.7% | 四类必选验收：中位耗时 $\le 120\text{ s}$、内存 $\le 2\text{ GiB}$、双端同步 $\le 5\text{ s}$、冲突 100% 拒写；审计 11 静/7 动全达标；L1 `.tif/.tfw ≤10 MB` 常规 $g\le\min(W/2,2\text{ m})$，超限过两阶段三指标门控 |
| **必做真田与实机** | 郭朝贺等[4]分期；Lyu 等[18]1 m/s 覆率 8.96%–16.69%；候选 T50 规范 | 三阶段推进：① 2027-03 三亚 1–2 块真田双人标注（Kappa 仲裁）、实际大疆机型导入与空地 $\ge 3$ 次清水预验证（限流程可行性）；② 6 月冻结后最终版正式导入与确认性清水飞行（仅核查重复性）；③ 第 9 月止损（防效归扩展） |

> **表注（统一符号与单位）**：主单位 `L/亩`（`1 L/亩 = 15 L/ha`）。$G$ 需求真值，$P$ 计划剂量（$D_{\text{plan}}$），$Y$ 回放剂量，$D_{\max}$ 最高档，$V_{(\cdot)}(f)=\sum_i A(i\cap\cdot)f_i/10000$（**L**），$V_{\text{full}}$ 满档基数；$R/N$ 高/非热点有效区，$L_R=V_R([G-P]_+)$、$L_N=V_N([P-G]_+)$、净代价 $C=\Delta L_R+\Delta L_N$ 单位均为 **L（升）**；比例指标 $H=L_R/V_R(G)$、$Z=V_{Z_0}(Y)/V_T(P)$、$U=V_T([P-Y]_+)/V_T(P)$ 的差值（$\Delta H, \Delta Z, \Delta U$）单位为**百分点（`pp`）**。

### 2.2 研究内容与拟采取的研究方法

全部地理重算与算法求解收敛于服务端，三大模块协同衔接：

**（1）模块一（M1）：轻量健康识别与分级人机复核（工程输入底座）**
- **多源接入与波段降级**：响应式 Web 端上传公开数据集或三亚实采正射影像（OpenDroneMap 拼接为可选），核验坐标参考系统（CRS）/仿射变换/NoData 并将 `EPSG:4326` 转至米制平面（通用横轴墨卡托投影 UTM / CGCS2000）支持 `512×512` 流式分块；多光谱启用归一化红边指数（NDRE）/NDVI/比值植被指数（RVI），纯 RGB 自动降级为可见光特征并禁用缺失波段指数。
- **双源硬禁喷、轻量二分与分级复核**：服务端将“人工边界外/水塘/障碍”与“自动阈值非稻候选”取并集生成 `HARD_NO_SPRAY`；采用无标注阈值或 Jenks 自然断点实现健康/疑似异常二分（连通域按完整作业格取窗）。状态机区分两类区域：① **确定禁喷区**（`HARD_NO_SPRAY` 与人工确认非病害异常 `REJECTED_NO_SPRAY`）全程保持严格 `0` 值，不受任何施药档覆盖；② **信息不足待复核区**（`REVIEW_REQUIRED`，含疑似非病异常与低有效覆盖残格 $0<r_{\text{valid}}<0.20$）以 `task_version` 乐观锁控迁移，放行前默认锁零 `LOCKED_ZERO_UNREVIEWED`，须于**处方生成后 24 h 内且不晚于起飞前（先到为准）**完成复核；逾期无法复核须由负责人显式签认择一兜底——预防基础档兜底（`FALLBACK_BASE_UNREVIEWED`，仅限硬禁喷外非混合有效区、不提档）或延后停喷（`DEFERRED_NO_SPRAY`）。凡复核或签认引起面积/剂量变化，放行前均须重算总液量并复验对应模式预算上限（模式 A 明示待复核面积预留规则以防重复计量）、稳流包络、档位跃迁与硬禁喷约束，通过后方可导出；任何变更自动作废旧 L1 包。

**（2）模块二（M2）：可复算一体化处方聚合与闭源边界响应失配评估/适配（核心方法）**
- **创新点 1（I1）：不规则有效面积约束下的保护分区、预算分配与流量约束一体化聚合**
  1. *互斥三路分流与流量预嵌入*：按航向与喷幅 $W$ 划格，按**严格互斥优先级**依次分入三集（两两不相交）：① $A_i=0$ 的硬禁喷/拒喷格入 $\mathcal{I}_0$；② 其余 $0<r_{\text{valid},i}<0.20$ 或含未复核异常格入 $\mathcal{I}_{\text{rev}}$（模式 A 签认兜底集 $\mathcal{I}_{\text{fb}}\subseteq\mathcal{I}_{\text{rev}}$ 与 $\mathcal{I}_{\text{elig}}$ 不相交）；③ 其余 $r_{\text{valid},i}\ge 0.20$ 且已复核格入 $\mathcal{I}_{\text{elig}}$。给定三档标称剂量 $d_0<d_1<d_2$（按 $[0,t),[t,0.60),[0.60,1]$ 得初始档 $\ell_i^{(0)}$，属受控工程规则假设），依据 $Q=0.09 D_{\text{mu}}vW=0.006DvW$ 与参数化稳流包络 $[Q_{\text{stable}},Q_{\max}]$（**仿真 `0.8–2.0 L/min` 为受控假设区间**，候选 T50 单泵 `0–12 L/min` **仅代表硬件能力边界，不证明低流量雾化均匀性**），对非零候选档经 $\Pi_Q$ 投影得 $\tilde{d}_{i,k}$ 并从初始档起对投影后等值档严格递增去重压缩得有效正增量步 $\Delta V_{i,s}^{\text{eff}}>0$（$s\in\{1,\dots,K_i\}$，消除 $0/0$ 失定义，详附录 A.1）。
  2. *统一决策模型与预算分配求解*：对合格格计 $\rho_i$、$A_{\max,i}$、$\kappa_i$、聚集标志 $e_i$、上限档 $\ell_i^{\text{cand}}=\min(2,\ell_i^{(0)}+e_i)$ 与优先评分 $p_i=\rho_i+\lambda_{\text{agg}}e_i\kappa_i$。设压缩有效阶梯的逐格二元变量 $y_{i,s}\in\{0,1\}$（同步记 $D_{\text{ref},i}$ 与 $D_{\text{plan},i}$），优先评分增量 $u_{i,s}=\gamma_{m_{\text{orig}}(s)}p_i\Delta V_{i,s}^{\text{eff}}$（$\gamma_1>\gamma_2>0$），固定 $t$ 时目标函数为：
     $$\max_{y\in\{0,1\}}\ \sum_{i\in\mathcal{I}_{\text{elig}}}\sum_{s=1}^{K_i} u_{i,s}\, y_{i,s}$$
     受五组同时生效约束（贪心与精确求解共享一致可行集）：① $\mathcal{I}_0$ 置 0；② $\mathcal{I}_{\text{rev}}$ 不提档（仅 $\mathcal{I}_{\text{fb}}$ 取 $\tilde{d}_{i,0}$）；③ 初始档以上最多提一档；④ 稳流包络投影；⑤ 总量约束如下。

     设 $D_i^0$ 在合格格取 $\Pi_Q(d_{\ell_i^{(0)}})$，模式 A 签认兜底格取 $\Pi_Q(d_0)$，其余待复核格及 $\mathcal I_0$ 取零。初始液量 $V_0=\sum_{i\in\mathcal I}A_iD_i^0/10000$。优化、公平检验与放行复验共用
     $$V(P)=V_0+\underbrace{\sum_{i\in\mathcal I_{\rm elig}}\sum_{s=1}^{K_i}\Delta V_{i,s}^{\rm eff}y_{i,s}}_{X}=\sum_i A_iD_{\rm plan,i}/10000\le B.$$
     模式 S 取 $B=0.08V_{\rm full}$。模式 A 取 $B=B_{\rm agro}=V_{\rm base}+B_{\rm inc}$，全有效区基础档预留 $V_{\rm base}=\sum_i A_i\Pi_Q(d_0)/10000$。设锁零或延后区未用预留为 $R_0$，初始超基础档液量 $J=V_0-V_{\rm base}+R_0$。总量约束等价于 $X\le B_{\rm inc}-(V_0-V_{\rm base})$，另保留 $R_0$ 不挪用，故实际可批 $X\le B_{\rm inc}-J$。即使 $V_0<V_{\rm base}$ 也不扩大增量额度。余额为负则该配置不可行。$R_0,J$ 的求和式见附录 A.1。模式 A 仅选 $V_0+R_0\le B_{\rm agro}$ 的阈值。重算时增量不超原批 $B_{\rm inc}$，总额不超原批总额与新基础量加获准增量上限两者的较小值。

  3. *精确求解与回退*。完整网格每实例优先采用 HiGHS 在 120 秒内证明最优的解，超时用五级排序贪心，报告相对上界的保守差距。 单位液量评分 $r=u/\Delta V^{\rm eff}$ 降序，平局、精确 Gap 与六格算例见[附录 A](appendix.md)。

- **创新点 2（I2）：闭源执行边界下的响应失配评估、仿真候选工作域识别与静态适配**
  鉴于大疆系列等闭源植保机仅支持文件级静态导入且往返航向相反，不将方向偏移默认烘焙进二维静态栅格，而是解耦为两支路径：
  1. **`I2-Dir`（离线响应失配评估与仿真候选工作域识别）**：沿各航段航向投影 $D_{\text{plan}}$，以模式 A 纯移位为主算子，以一阶惯性加纯滞后（FOPDT，模式 B）、启停不对称与 ±10% 航速扰动为必做跨模型回放（尾窗 $\ge 24\text{ m}$，硬保护前置锁零，模式 B 截断上限约 `0.0013 L/亩` 即冻结 `0.02 L/ha`）；在 1 s 驻留与硬保护公共模板上，于 `[0.75, 1.25]` s 开展 3/5/9 点搜索与二级 $L_1$ 损失平局裁决（详附录 B.3），结合无绕行 5 层离线红线树识别给定模型与参数范围内的**仿真候选工作域**与阻断域。`I2-Dir` 输出 CSV 仅用于离线仿真评估与独立审计，不作为实机飞控输入或实机作业效果依据。
  2. **`I2-Stat`（面向 L1 的无方向静态适配）**：利用最短可执行斑块、稳流包络与对称保护缓冲过滤静态 $D_{\text{plan}}$ 交 L1 交付，单独对照评估跳档频次、保护越界与稳流合规，明确不抵消方向性时延。部署退避仅由可观测前置条件（`lag_unknown`、强风逆向风险 `wind_reversal_risk`[30]、清水过渡带极差 $>0.5\text{ m}$）触发。

**（3）模块三（M3）：减重端云业务流程、L1 交付与隔离审计（工程交付载体）**
- **减重端云与隔离审计**：单主机 Python API + SQLite 乐观锁 + 单串行命令行接口（CLI）进程 + 兼容桌面与手机浏览器的响应式 Web GIS（支持局域网离线运行；Android 轻壳与弱网续传为可选扩展），配合代码隔离独立回读审计器输出总量、局部/50% 穿越偏移、硬保护与失配四维报告（轮询细则与 11 静/7 动故障清单见附录 C.4）。
- **L1 交付边界与步长门控**：具体大疆机型确认列 2027 年 3 月前前置里程碑；候选机型 T50 调研结论（`.tif/.tfw ≤10 MB`、云平台 2–5 档默认 `1 m×1 m`、智图 `5 m×5 m`、RTK ±10 cm、支持不喷区与单侧喷洒、无 CSV/MSDK/PSDK 泵控，原始链接见附录 D.2）仅作候选预案，若实际机型不同须重新核验官方导入规范与执行包络。交付包中仅未压缩 Float32 `.tif/.tfw`（`L/亩` 主单位附 `1 L/亩=15 L/ha`）对接官方导入链，`GeoJSON/JSON` 用于 GIS 溯源，`CSV` 用于离线仿真；设计层同时提供不喷区矢量与栅格 0 值双重约束。常规导出步长满足 $g\le\min(W/2,2\text{ m})$，超限自动转入降级兼容模式，在导出与导入重采样两阶段按精确相交面积核查面积损失（$>10\%$）、液量偏差（$>10\%$）与热点保留（$<85\%$，附录 C.4），无法定量核查时标记 `DEVICE_ADAPTATION_UNVERIFIED`。

### 2.3 拟解决的关键问题与特色创新点

#### 2.3.1 拟解决的关键问题

1. **不规则有效面积下的多约束一体化可复算聚合**：协同处理异质有效面积、双源硬禁喷、分级复核、紧预算分配与稳流包络约束，实现可计算、可复现与公平比较；
2. **闭源执行边界下的响应失配量化与静态适配解耦**：在商用机仅支持静态导入约束下，通过跨模型仿真界定仿真候选工作域，并与无方向 L1 静态适配严格分离；
3. **零商业 GIS 业务贯通与分阶段实机验证**：在 15,000 元经费与单人周期内贯通端云复核、隔离审计及三亚真田标注、机型导入与冻结系统确认性清水飞行。

#### 2.3.2 特色创新点（2 项方法与应用集成创新）

学术创新聚焦模块 2 两项可计算、可证伪方法（模块 1、3 为工程底座与交付载体）：

1. **创新点 1（I1）：不规则有效面积约束下的保护分区、预算分配与流量约束一体化处方聚合方法**。定位为**方法与应用集成创新**：针对标量均值[24]与占比阈值[19,25]对空间形态不敏感及既有稻田方案缺像素级封闭分流与流量解耦[4,13,14]的不足，构建“三路封闭分流—双源硬保护与分级复核—聚集抗噪优先—流量包络预嵌入—紧预算整数规划/单位液量优先评分贪心与 `SciPy/HiGHS` 精确差距核查”一体化可复算框架。以强基线（`A0 / A1_shared / A1_perscale / A2 / A2-Opt`）与四项独立消融检验组合及组件增量，双门槛定位为跨 2/4/8 m 统一参数化配置选项；模式 S 与模式 A 分离，反相关情景（`neg`）如实披露边界并保留关闭提档开关。
2. **创新点 2（I2）：闭源执行边界下的响应失配评估、仿真候选工作域识别与静态适配方法**。立足商用机静态文件边界，解决高速滞后错位[15,16]与二维统一平移/方向烘焙在往返航段致误差翻倍的矛盾，解耦**离线响应失配评估与仿真候选工作域识别（`I2-Dir`）**同**L1 无方向静态适配（`I2-Stat`）**。前者整合公共模板、临界短段刚体平移、同区间多情景搜索（二级 $L_1$ 裁决）、必做跨模型测试与 5 层离线红线树（含 $U\le 35\%$），界定给定模型与参数范围内的仿真候选工作域与阻断域；后者单列评估静态可执行性。离线结果仅用于机制评估与工作域识别；未过工程标准时采用 `B1`+约束模板+可观测退避作为稳健基准。

### 2.4 技术路线

课题沿“轻量分类与分级复核 → 可复算一体化聚合 → 离线失配评估与静态适配解耦 → 减重端云与隔离审计 → 仿真与三阶段真田/实机验证”推进，总体技术路线见图 2-1。

```mermaid
flowchart TD
    A["数据源：公开多光谱数据集 / 合成地块（开发100-107；留出300-323）\n三亚真田实采：1-2块稻田（2027-03窗口，双人四类标注+仲裁）"] --> B1
    subgraph M1["模块1：轻量健康识别与分级人机复核（工程底座）"]
        B1["4326转米制双轨与波段自检/RGB降级"] --> B2["双源HARD_NO_SPRAY并集与自然断点二分"]
        B2 --> B3["禁喷永久锁0｜信息不足区24h内且起飞前复核/签认+放行复验"]
    end
    B3 -->|"健康图+禁喷层+复核签认"| C1
    subgraph M2["模块2：两项核心方法创新（I1可复算一体化 + I2评估/适配双轨）"]
        C1["创新点1（I1）：不规则有效面积保护分区+紧预算分配+稳流预嵌入\n整数规划/单位液量优先评分贪心+精确差距核查｜模式S与模式A分离"] --> C2D["创新点2评估支（I2-Dir｜离线评估与仿真候选工作域识别）\n公共模板+短段平移+多情景+跨模型5层红线"]
        C1 --> C2S["创新点2适配支（I2-Stat｜闭源L1无方向静态适配）\n最短可执行斑块/稳流包络/对称缓冲（不抵消方向时延）"]
    end
    P["航线/响应假设与可观测退避标志"] --> C2D
    C2D -->|"SwathInstructionSchema v1 CSV\n（仅离线仿真评估与审计）"| D2
    C2S -->|"无方向合规D_plan"| D1
    subgraph M3["模块3：减重端云业务流程、L1交付与离线仿真—审计链"]
        D1["单主机后端+SQLite乐观锁+响应式Web GIS\n（Android轻壳与弱网续传为可选）"] --> D3["L1合规包（.tif/.tfw预案≤10MB、L/亩对接实际大疆机型）\ng≤min(W/2,2m)常规 / 超限过两阶段三指标门控\n设计层不喷区+0值双重约束｜GeoJSON/JSON用于GIS溯源"]
        D2["代码隔离独立回读审计器\n（四维报告+11静/7动故障注入）"]
    end
    C1 -.->|"版本化独立参照包"| D2
    D2 --> E1["Tier 1 仿真与软件验收：I1三情景四消融 + I2跨模型工作域 + T6四类验收"]
    D3 --> E1
    D3 -->|"三阶段实机推进（第9月止损）"| E2["①2027-03预验证：三亚真田标注+机型导入+清水流程打通\n②2027-06冻结后：最终版本重新出图+正式导入+确认性清水飞行\n③第9月补测止损（生物防效归扩展研究）"]
```

**图 2-1 课题总体技术路线图**

### 2.5 实验方案与分阶段实机验证设计

#### 2.5.1 合成算法验证与外部效度界定（Tier 1）

- **数据基础与外部效度界定**：先以公开多光谱数据集检验 M1 接入、降级与坐标流程；可控算法机制比较基于本地合成地块（96×32 m、0.1 m/px、8 条 4 m 往返航带，开发集 `100–107` 8 幅、正式留出集 `300–323` 24 幅隔离，需求标签在斑块组内独立随机洗牌以消除循环验证，见附录 B.2）。**外部效度限定**：24 幅留出图系同一合成生成机制下的 24 次独立随机实现，不等同于 24 个独立真实稻田地块；全部仿真结果按“需求–聚集情景 × 非稻档位 `H0–H3` × 2/4/8 m 尺度 × 跨模型算子族”分组报告，结合 T4 敏感性与三亚真田形态校核，结论限定于算法机制与仿真有效性，不外推田间生物防效。
- **分层实验矩阵（冻结公式与红线细则见附录 B.3 及[实验方案](03_experiment.md)）**：
  1. **T0 解析核验**：校验三路分流、跨块连通、`1 L/亩=15 L/ha`、$Q=0.006DvW$、平局裁决、短段平移、模式 B 保护边界与往返反例（5 组算例见附录 C.4）。
  2. **T1 & T1-Ab（I1 强基线对照与四消融）**：在 `[模式 S]` 固定预算上限 $V(P)\le B=0.08V_{\text{full}}$（全样本 24/24）下对比 `A0 / A1_shared / A1_perscale / A2 / A2-Opt`，依次检公平前置（$\overline{V(P)/B}\ge 0.90$、归一化差 $|\overline{\delta V}|\le 0.01$ 且 95% 区间 $\in\pm 0.02$）与 Bonferroni 联合上界（$\alpha_{\text{adj}}=0.025/3$：$\Delta H\le -2.0\text{ pp}$、$\Delta L_R<0\text{ L}$、$C\le 0\text{ L}$），并实施四项独立消融（抗噪、低覆盖锁零、双源保护、单因子门槛）；A2-Opt 按初始档与提档的累计优先评分联合择定 $(t,y)$（见实验方案 §3.1），不读取需求真值。冻结前须在开发集 `100–107` 实测提档触发率、`NO_FEASIBLE_STEP` 率及与 A2 的差异，未过非退化核查则仅作探索。新增 A2-Opt 与 A1_perscale、A2 同条件逐对过公平前置，另设单侧比较族，每项上界取 $0.025/6$，两对均达上述三项才称整体优效，否则保留原方案。另在 `[模式 A]` 辅验预防基础档包络下限与禁喷 0 值边界。
  3. **T2 & T3 & T5（I2 失配评估与工作域识别）**：`I2-Dir` 固定 4 m 处方与 1 s 公共模板，对比 `B0 / B1 / B2 / Ours`（主配置冻结为 `[0.75, 1.25]` s 9 点 $\Delta x$-对齐 + $\alpha_{\text{zero}}=0.5$），按冻结开发集导出工程标准（4 项联合上界 $\alpha_{\text{adj}}=0.025/4$ + 跨情景规则，见附录 B.3）检验增量，并在全 24 图执行 T5 跨模型压力测试（模式 B 惯性 + 启停不对称 + ±10% 变速 + 极端时延）与 5 层离线红线树（含 $U\le 35\%$），标定给定模型与参数范围内的仿真候选工作域与阻断域。`I2-Stat` 单列评估跳档频次、保护越界与稳流合规。
  4. **T6（端云验收与独立审计）**：执行 11 静/7 动故障注入与四类端云必选验收（耗时 $\le 120\text{ s}$/内存 $\le 2\text{ GiB}$、双端同步 $\le 5\text{ s}$/冲突 100% 拒写、RGB 降级与锁零 100%、L1 6 类故障必拒与 9 点坐标差 $\le 0.01\text{ m}$）。

#### 2.5.2 必做真田证据链、三阶段实机验证与清水定量判据

目前已确认**海南南京农业大学三亚研究院稻田可用（2027 年 3 月窗口）、大疆系列植保机可协调（飞手与账号一并协调）且空地清水试飞可行**；田块具体位置/面积/标注许可、是否确为 T50、具体主要病害种类及空地审批列为 2027 年 3 月前前置确认项。实机与真田验证按“**3 月预验证 → 6 月冻结后最终版本正式核验 → 第 9 月补测止损**”三阶段推进（表 2-2，详细规程见附录 C.2–C.3）。

1. **三亚真田监测证据链与形态校核**：2027 年 3 月前与三亚研究院核实目标田块生育期及当季病害发生情况，并与导师组按“匹配生育期与常发规律、具可辨识冠层空间聚集特征、具明确登记标签”原则选定一种主要目标病害及对应药剂（若 3 月现场未出现可标注目标病害，则将真田监测结论限定为冠层异常识别与田块空间形态校核）。实地采用**四类标注**（0 健康稻田、1 目标病害（轻/中/重度及证据来源）、2 非病害冠层异常（倒伏、缺株、缺肥、机械损伤）、3 非稻或水体等硬禁喷区，30–60 定位样点及多边形），由**研究生本人 + 1 名农学/植保背景人员背靠背双人独立标注**、**导师组或基地植保专家第三方仲裁**，报告双人一致性 Cohen's Kappa（预设目标 $\kappa_{\text{ann}}\ge 0.75$）与总体一致率 $P_o$。基于 1–2 块田，分别报目标病害识别、非病异常拒喷、硬禁喷区分及复核改判率。部分细标时，分类指标仅统计四类参考标签完整的覆盖区。缺类按实际非空类别计算 Kappa 并注明缺类。二分筛查后区分 1/2，确认 2 拒喷、3 硬禁喷，未决转复核（[附录 C.3](appendix.md)）；同时统计真田非稻/残格比例、病斑面积分布、典型尺度与空间聚集特征（$\kappa$ / Moran's $I$），校核合成形态相容性（参与开发校准的真田不重复计为独立外部测试集）。
2. **空地清水试飞定量验收判据与环境记录（均为课题预设工程验收值，非行业标准，须结合空白对照与首飞标定复核；$\ge 3$ 次重复试飞仅核查重复性）**：
   - **过渡带位置提取与重复性**：沿航线跨阶跃边界等间距（`0.5/1.0 m`，两侧各 $\ge 8\text{ m}$）布设水敏纸阵列，图像分割得 $c(x)$，取上下游稳定段均值按线性插值求半幅 $c_{50}=0.5(c_{\text{low}}+c_{\text{high}})$ 穿越点 $x_{50}$、过渡宽 $w_{10-90}$ 与偏移 $\Delta x=x_{50}-x_{\text{plan}}$；预设 3 航次极差 $R_{\Delta x}\le 0.5\text{ m}$，同步报告平均有符号/绝对偏移以区分重复性与系统偏移（异常曲线标不可估计）。
   - **禁喷区沉积可接受阈值**：在“不喷区矢量+0 值处方”联合配置禁喷区核心区（距边 $\ge 2\text{ m}$）布纸，上风向布空白纸扣底噪；参考[18]预设核心区覆盖率中位数与均值 $\le 1.0\%$ 且单张最大 $\le \min(2.0\%,\ 5\%\, c_{\text{stable}})$，记录拖尾距离；缺可定位泵状态/流量等直接执行证据时物理关泵标未验证。
   - **总量允许偏差**：首飞死体积标定与 $\ge 3$ 次正式飞行分立，正式航次扣除标定死体积后预设 $|V_{\text{meas}}-V_{\text{plan}}|/V_{\text{plan}}\le 10\%$。
   - **飞行与微气象记录**：每次正式飞行含配对正/反向航段，逐航次归档航高、设定/实测航速、喷幅、正/反向标志、作业高度实时风向/风速（预设建议 $\le 3.0\text{ m/s}$）、温湿度及机型/喷嘴/固件/App 版本。

**表 2-2 三阶段必做真田与大疆系列实机验证里程碑**

| 阶段 | 时间节点 | 核心任务与版本口径 | 交付与边界限定 |
| :--- | :--- | :--- | :--- |
| **第一段：预验证** | 2027-03 窗口（前锁机型与病害） | 三亚 1–2 块真田（面积待确认）多光谱采集与双人四类标注；前期原型/标准阶跃与联合禁喷包开展实际大疆机型（T50 候选预案，非 T50 重核）导入与空地 $\ge 3$ 次清水流程打通 | 标注集、案例识别与形态报告、预验证记录；**限流程可行性与形态锚定** |
| **第二段：冻结后正式核验（必做）** | 2027-06 冻结后（延至 7 月初） | 用**6 月冻结最终系统版本**重新生成处方，完成 $\ge 1$ 次正式官方导入（落点/单位/不喷区/重采样）及 $\ge 1$ 轮（$\ge 3$ 航次）确认性空地清水飞行（按上述定量判据与正反向环境记录） | **最终系统版本**导入截图/重采样复核（不可定量标 `DEVICE_ADAPTATION_UNVERIFIED`）、重复性、沉积与总量对账档案 |
| **第三段：补测止损** | 2027-09（4–8 月留弹性） | 前两段受天气、审批或机型重适配受阻时的最终补测检查点 | 逾期未完成则收口至离线仿真与文件合规并报中期调整范围（防效归扩展） |

#### 2.5.3 可行性分析

核心算法与端云栈全开源，借 `MacBook Air`（可选实验室 `Windows` 电脑）与公开多光谱数据可在 3 月前完成管线与预验证准备，开发集 `100–107` 已通过原 I1/I2 预检；M3 减重留出 2–3 周缓冲；三亚稻田、大疆系列机/飞手/账号及空地清水均已确认可用或可协调，规模匹配 15,000 元经费与 32 周（24 周压缩线）周期。

---

## 三、研究基础

### 3.1 研究工作积累与已有成绩

1. **文献核查与预检**：完成 51 篇核心文献索引（近 5 年 44 篇，含 12 张深读卡与 3 篇农艺空间聚集文献），完成 19 篇 2026 年文献与候选大疆 T50 官方接口核查（附录 D），在开发集 `100–107` 跑通 I1 异质面积与 I2 往返反例预检。
2. **专业基础与起点**：具 Python 编程与常用 GIS 操作基础，初步了解 Web 前端与遥感原理，拟重点补强 GDAL/Rasterio、后端联调与自动化测试；暂无科研项目、竞赛、论文或软著经历，以本课题为系统科研与工程训练起点。

### 3.2 现有条件与待对接事项

1. **已确认条件**：计算端具 `MacBook Air`（可选实验室 `Windows` 电脑）；数据端具公开多光谱数据集，确认海南南京农业大学三亚研究院稻田可用（2027 年 3 月窗口）；设备场地端确认大疆系列植保机（飞手与账号同协调）与空地清水可行；农艺端确立“恒浓度变液量”预防基础档与单种主要病害+登记标签药剂案例路线。
2. **3 月前待对接项**：三亚田块具体位置、面积、3 月生育期与标注许可；主要目标病害具体种类（与导师组确认）；实际机型是否 T50（非 T50 重核官方导入链与包络）；飞手/账号及空地飞行审批。

### 3.3 可能遇到的困难及解决措施

**表 3-1 潜在困难与拟采取的解决措施**

| 潜在困难与风险 | 拟采取的解决措施与退路 |
| :--- | :--- |
| **1. 3 月无目标病害或 `neg` 退化** | 3 月前核实生育期并选定目标病害；无病害则结论限定冠层异常与形态校核；`neg` 如实报告边界并设关闭提档开关[28]。 |
| **2. I1 紧预算差距或双模式混淆** | 紧预算下结合单位液量优先评分贪心与 `SciPy/HiGHS` 精确核查；模式 S 与模式 A 分立，以 `A1_perscale` 与四消融检增量。 |
| **3. I2 跨模型失配或未达标准** | 未过工程标准即采用 `B1`+约束模板+可观测退避，以 5 层红线树标定仿真候选工作域与阻断域，不外推实机提升。 |
| **4. 机型非 T50 或 3/6 月窗口受阻** | 3 月前锁机型，非 T50 即重核导入链与包络；4–8 月留补测弹性，第 9 月未完成收口离线与文件合规；极差 $>0.5\text{ m}$ 取消方向回投。 |
| **5. 粗步长、未复核或工期紧张** | $g>\min(W/2,2\text{ m})$ 入两阶段降级门控；未复核 24 h 内且起飞前签认兜底并放行复验；Android/弱网列可选，留 24 周压缩线。 |

---

## 四、研究计划和进度

按单人 32 周（8 个月）主线推进，串接 3 月预验证、6 月冻结后最终版正式实机核验与第 9 月止损点，第 9–12 月送审定稿与可选扩展（另备 24 周压缩线），见表 4-1。

**表 4-1 研究计划与阶段进度表**

| 研究阶段 | 时间 | 主要工作任务 | 里程碑/止损点 |
| :--- | :--- | :--- | :--- |
| **一：环境与 MVP** | 第 1 月（2026.12–2027.01） | 锁 `MacBook Air` 环境；建 CLI 原型，跑通双模式、$Q=0.09D_{\text{mu}}vW$、往返反例与回读 | 跑通 CLI 与 T0 |
| **二：公开管线与锁定** | 第 2 月（2027.01–02，**3 月前**） | 公开数据跑通 M1 五步与复核；**锁定实际大疆机型（非 T50 重核）与目标病害**，核实三亚生育期，备齐标准阶跃/禁喷 L1 预验证包并完成飞手/空地对接 | M1 可复跑；锁机型、病害并备齐预验证包 |
| **三：三亚预验证** | 第 3 月（**2027-03 窗口**） | **第一段预验证**：三亚 1–2 块真田采集与双人四类标注（Kappa 仲裁）；实际机型首次导入；空地 $\ge 3$ 次清水流程打通（限流程可行性与形态锚定） | 产出标注、案例/形态统计与预验证记录 |
| **四：I1 算法冻结** | 第 4 月（2027.04） | 锚定真田形态，实现 I1 整数规划/贪心与精确差距核查、五组对照、三情景、四消融及模式 A 辅验（仅 `100–107` 调参） | 冻结 I1 规则与参数，双模式分立通过 |
| **五：I2 与审计定型** | 第 5 月（2027.05） | 实现 `I2-Dir`（跨模型+5 层红线）、`I2-Stat` 与隔离审计器并过 T0 及 11 静/7 动故障 | 冻结 I2 参数、红线与审计规则 |
| **六：冻结与最终版实机核验** | 第 6 月（2027.06） | 搭端云与 L1 门控，过 T6 四类验收并**冻结最终版本**；**第二段必做实机核验**：用最终版本重出图，完成 $\ge 1$ 次正式官方导入与 $\ge 1$ 轮确认性清水飞行（受阻延至 7 月初） | 冻结端云；产出**最终版本**正式导入与定量清水档案 |
| **七：留出与初稿** | 第 7–8 月（2027.07–08） | 第 7 月**解封留出集 `300–323`** 一次运行 T1–T5（可选实验室 `Windows`）；汇总实测并撰论文初稿 | 输出分组仿真表、候选工作域与初稿 |
| **八：止损与定稿** | 第 9–12 月 | **第三段｜第 9 月补测止损点**（逾期收口论文口径并报中期评估）；定稿答辩，余量做防效/Android 轻壳等扩展 | 送审定稿、归档复现资料与答辩 |

---

## 五、预期研究成果

1. **专业硕士学位论文 1 篇**：完成《基于水稻病害监测的无人机施药处方生成与作业技术》学位论文并通过送审与答辩。
2. **开源端云软件原型与可复现试验档案 1 套（论文工程支撑材料）**：涵盖 M1 轻量识别与分级复核、I1 可复算一体化处方聚合（含精确差距核查）、I2 响应失配评估/仿真候选工作域识别与静态适配、L1 门控交付（候选 T50 `.tif/.tfw ≤10 MB` 预案，按实际机型复核）、隔离回读审计器及三阶段实机试验档案。

---

## 六、研究经费预算与来源

本课题零机载硬件改装、核心软件全开源，研究经费总额 15,000 元，由课题组经费支持，明细见表 6-1。实际田间与试飞协作中，依托单位或合作基地可能承担的部分仪器设备使用、飞手协助及基地住宿等支撑成本尚待对接确认，当前预算仅列支课题组直接支出项。

**表 6-1 研究经费预算框架表**

| 序号 | 预算科目 | 用途说明 | 金额（元） |
| :--- | :--- | :--- | ---: |
| 1 | 计算与开发支撑费 | 个人 `MacBook Air` 与实验室 `Windows` 电脑环境维护、局域网与存储介质（零商业 GIS 费用） | 2000 |
| 2 | 数据与测试耗材费 | 公开数据整理、三亚 1–2 块真实稻田采集及两阶段空地清水试飞耗材（水敏纸、风速/量测标定具等） | 5000 |
| 3 | 文献与论文印制费 | 文献检索查新、学术资料获取及学位论文排版印制装订费 | 5000 |
| 4 | 调研与协作差旅费 | 稻区农技调研、三亚真田采样及大疆系列实飞协作差旅费 | 3000 |
| **合计** | — | — | **15000** |

**经费来源**：课题组经费（15,000 元，田间采集与实飞协作耗材及差旅按实施节点列支；依托单位可能分担的设备/飞手/住宿支撑成本待对接后另行确认）。

---

## 七、文献综述

植保无人机精准变量施药融合低空遥感感知、地理信息决策、机电流量控制与农艺评估，是航空植保的重要方向[5,7,8]。随着我国农业无人机规模化普及，水稻飞防正由粗放均量向按需变量转型[1,6]。本章围绕三大模块评述国内外进展与研究边界。

### 7.1 水稻健康遥感监测与轻量大类分类研究进展

低空无人机多光谱与可见光遥感广泛用于稻田胁迫制图[10,21]。Wang 等[10]梳理 373 篇水稻遥感文献指出红边与近红外对叶绿素衰减敏感，但大田泛化受光照、生育期与多胁迫并发制约；曹英丽等[21]与 Xu 等[12]均指出监测研究多止于病级判别、缺乏向变量装备的衔接。

单病精分研究多依托受控试验：Liang 等[13]基于辽宁两年单品种人工诱病叶瘟（1,801 个感兴趣区 ROI、14 维特征）在 181 条留出集上取得三路融合与单 RF 均 98.90% 的总体精度（5×5 分组交叉验证单 RF 99.63% 略高于集成 99.33%）；张占峰等[33]以 NDRE/NDVI/RVI 轻量集成获稻瘟病分级 91.18% 准确率与 90.67% F1；Yuan 等[34]借星机辐射匹配输出白叶枯病三级图。但 Eeckhout 等[9]审查 117 篇无人机病虫害人工智能（AI）论文发现，57 篇仅作同田同日切分、仅 13 篇设独立测试集，单田高分难以代表跨田稳健性。

多异常混发稻田中，Li 等[11]基于韩国 400 小区（8 cm 地面采样距离 GSD）多光谱影像分割 5 类冠层，增强组 mIoU 仅 62.88%（稻瘟病交并比 IoU 60.87%），反映出光谱混叠与非病害误喷风险。相比之下，Aziz 等[22]以植被指数自然断点划分健康、受害与非稻三类（NDREI 901.22 m² vs NDVI 963.18 m²，差 6.88%）；Zhang 等[35]结合高低空复拍在平坦场地测得定位均值误差 13.2 cm、稻田航摄 4.00 s/亩。可见前端采用双源非稻硬禁喷、轻量大类二分与分级人工复核具有较强工程可行性[9,11,22]，并可保留监督模型扩展接口[13,34]。

### 7.2 施药处方生成与作业执行适配研究进展

综合张智凯等[2]、Taseer 与 Han[36]及 Delavarpour 等[3]综述，变量施药分图基离线与机载在线两类；受载荷与风场制约（早期在线视觉支持向量机 SVM 单帧耗时 0.116 s[23]），水稻实践普遍采用图基离线路线[4,7,13,14]。

**（1）空间网格聚合、农艺聚集边界与装备粒度匹配**

Huang 等[37]用 0.5×0.5 m 网格比较先拼后分与先分后拼（OA 0.9096 vs 0.9074）；Nikolić 等[19]在玉米田（MLC >1%）表明细化单元可将计划面积由 14.59% 降至 4.48%；Chen 等[38]地面喷杆 0.5×0.2 m 处方节药 48.7%，凸显地面单喷头与多旋翼整机喷幅的粒度差异。多档无人机方面，Li 等[24]对棉花黄萎病按 5×5 m 格取均值，Joy 等[25]对甜菜杂草取占比阈值，Liang 等[13]选 16×32 m 输出 30 格叶瘟处方但未披露混合格规则。此类标量统计在像元频数不变、仅重排位置时结果不变，难以分辨连片病斑与孤立噪点。植物流行病学中，Guo 等[26]在中国 6 块稻田检出稻瘟病 5–10 m 局域空间自相关；Savary 等[27]证实农户稻田纹枯病呈强聚集近邻扩展；Yang[28]指出定点变量杀菌适于空间较稳定病害，快速空传病害仍宜均喷。三项证据共同划定农艺边界：空间聚集支持抗噪与资源优先分配，但不直接推导特定剂量公式。张宋超团队[7]与 Zhang 等[17]进一步指出网格尺度须受斑块、定位、时延与喷幅协同约束。

**（2）农艺剂量映射与稳流约束**

Garcia-Ruiz 等[39]验证“恒浓度变液量”在葡萄园可减铜 33%–44%。水稻案例中，韦孟堂[40]分组边界交叠且剂量计量衔接不完整；Krishna 等[41]结合 DJI T20 给出 10–20 L/ha 区间但缺可复算映射式；郭朝贺等[4]联动 T20 报病虫害节药可达 20%（未披露传输通道）；Guo 等[14]按连片稗草计数 >10% 提全量指导 T50，并发现 50%–70% 低档水敏纸均匀性明显劣于 85% 档，提示须将标称目标与稳流包络解耦处理。

**（3）流量换算、闭源接口、响应失配与气象退避**

温鑫伟等[29]给出 $Q=60MWv$，折合即 $Q=0.006DvW=0.09D_{\text{mu}}vW$。商用接口上，[14]、Chen 等[42]（玉米田 DJI T60，70% 档变异系数 CV 8.2%）与 Zhang 等[43]（ArcGIS Pro 向 T50 共享处方）均依赖商业 GIS，Zhao 等[44]则打通开源 QGIS 至地面喷杆。动态滞后上，漆海霞等[45]在 2 m/s 推断执行 <0.3 s、2.2 m 趋稳；Wen 等[46]未加比例—积分—微分控制（PID）滞后约 300 ms；预印本 Masoudi 等[15]实飞测得泵稳定 2.75 s 且位置主效应显著（$p=0.001$）。前馈方面，Dong 等[47]将地面条带机边界偏移由 0.69 缩至 0.29 m；Wang 等[16]在改装脉宽调制（PWM）阀上按 0.97 s 前瞻 4.85 m，使日志滞后由 3.87 缩至 0.32 m、非零 SA 达 91.56%–97.32%；Zhang 等[17]归纳一阶惯性加纯滞后框架。气象外推上，Fang 等[30]借计算流体力学（CFD）证实强迎风可令偏移反向，Zhu 等[48]、Li 等[49]与 Huang 等[50]揭示尾流漂移与雾滴谱对真实沉积的影响，说明离线评估不能替代气象防漂移控制。

### 7.3 系统集成与分层评估研究进展

综合 Jiao 等[51]、Ye 等[8]与 Wang 等[5]综述，智能施药核心瓶颈在于感知、决策、执行与反馈弱耦合，须区分“执行器控制闭环”与“施药质量闭环”[5]。既有实现分三类：单片机嵌入式方案（[29]通信响应 10–45 ms；[46]50 ms 霍尔反馈仿真）；树莓派外挂改装方案（[18]稻田 1 m/s 测得 0.88 m 入区偏差与 0 档覆盖 8.96%–16.69%；[31]目标区单纸覆盖跨 0.03%–77.46%）；软件定义路径（[20]开源 AgriMapper 缺复核互锁与独立审计；[14]依赖多商业 GIS 中转）。

评估范式上，依据[7,8]本课题区分文件合规、离线仿真评估、分阶段真田/实机验证与扩展田间防效四层级。徐广春等[1]测得稻田冠层风速 0–5.4 m/s，印证微气象显著影响沉积；Poss 等[32]借全球导航卫星系统（GNSS）轨迹台架复现（整行流量 RMSE 7.2%–7.7%）指出整行总量易掩盖单格错位。据此，本课题以隔离回读审计器穿透总量表象，并衔接两阶段实机导入与空地清水定量验证。

### 7.4 文献评述与研究启示

综上，本课题提炼三点启示：① 前端采用轻量大类二分并明确区分确定禁喷与待复核区，田间案例收窄为单种主要病害与登记标签药剂；② 中游将 I1 聚焦不规则有效面积保护/预算/流量一体化可复算建模，将 I2 立足闭源接口聚焦离线响应失配评估、仿真候选工作域识别与静态适配解耦；③ 下游以减重端云与隔离审计替代商业 GIS，通过“3 月预验证 → 6 月冻结后最终版本正式核验”两阶段实机验证完善证据链。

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
