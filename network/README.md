# 论文知识谱系：纵向光场纳米加工

共 35 篇论文、62 条关系，围绕 Li, Allegre & Li, *Light Sci. Appl.* 11, 339 (2022)。由 Claude 起草，Antigravity 审稿补充；标 🅰 的论文由 Antigravity 补充。所有 DOI 已经 Crossref 核对。

**[▶ 打开交互版（调查板 + 时间线）](https://zkx1234567.github.io/longitudinal-field-review/network/)**

![论文谱系调查板](../figures/paper_network_board.jpg)

毛线颜色：🟥 竞争/对照　⬛ 批判检验　🟦 方法继承　⬜ 理论基础　🟩 实验验证　🟨 后续发展

## 目录

- [超快电子激发](#超快电子激发)（6 篇）
- [矢量聚焦光学](#矢量聚焦光学)（7 篇）
- [偏振调控加工](#偏振调控加工)（7 篇）
- [数据与边界](#数据与边界)（4 篇）
- [吸收与等离子体](#吸收与等离子体)（3 篇）
- [能量弛豫与去除](#能量弛豫与去除)（6 篇）
- [高深宽比纳米孔](#高深宽比纳米孔)（2 篇）
- [全部关系](#全部关系)

## 超快电子激发

*光场如何把电子从价带拉出*

### Keldysh 1965

L. V. Keldysh. **Ionization in the field of a strong electromagnetic wave**. Sov. Phys. JETP 20, 1307–1314. —

| | |
|---|---|
| 研究方向 | 强场电离理论 |
| 创新点 | 统一多光子电离与隧穿电离，用 Keldysh 参数 γ 判别两者。 |
| 局限性 | 单电子、静态能带近似；对固体需用约化质量形式，且不含碰撞与雪崩。 |
| 与 Li 2022 的关系 | 本综述用固体形式 γ_s 算得 100–260 nJ 时 γ≈1.4–0.87，处于多光子–隧穿过渡区。 |
| 关系 | → Stuart et al. 1996（理论基础：光电离速率）<br>→ 本综述 2026（方法继承：γ_s 判区） |

### Stuart et al. 1996

B. C. Stuart, M. D. Feit, S. Herman, A. M. Rubenchik, B. W. Shore, M. D. Perry. **Nanosecond-to-femtosecond laser-induced breakdown in dielectrics**. Phys. Rev. B 53, 1749–1761. [DOI](https://doi.org/10.1103/PhysRevB.53.1749)

| | |
|---|---|
| 研究方向 | 超快激光损伤阈值 |
| 创新点 | 测量电介质损伤阈值随脉宽从 ns 到 fs 的变化，建立多光子 + 雪崩电离速率方程模型。 |
| 局限性 | 以宏观光斑阈值为对象；速率方程参数唯象，不描述纳米尺度空间结构。 |
| 与 Li 2022 的关系 | “确定性阈值”概念的来源——fs 损伤阈值陡峭，是用阈值效应解释亚衍射加工的前提。 |
| 关系 | ← Keldysh 1965（理论基础：光电离速率）<br>→ Lenzner et al. 1998（实验验证：阈值确定性）<br>→ Rethfeld 2004（理论基础：雪崩模型细化） |

### Lenzner et al. 1998

M. Lenzner, J. Krüger, S. Sartania, Z. Cheng, Ch. Spielmann, G. Mourou, W. Kautek, F. Krausz. **Femtosecond optical breakdown in dielectrics**. Phys. Rev. Lett. 80, 4076–4079. [DOI](https://doi.org/10.1103/PhysRevLett.80.4076)

| | |
|---|---|
| 研究方向 | 超短脉冲击穿 |
| 创新点 | 在 5 fs–ps 脉宽下测量熔石英等的击穿阈值，表明极短脉冲下多光子电离主导、阈值确定性增强。 |
| 局限性 | 宏观光斑；材料限于少数电介质。 |
| 与 Li 2022 的关系 | 支持“fs 脉冲阈值确定、可用阈值切出小于光斑的结构”这一原文隐含前提。 |
| 关系 | ← Stuart et al. 1996（实验验证：阈值确定性）<br>→ Joglekar et al. 2004（方法继承：阈值切光斑）<br>→ Gattass & Mazur 2008（理论基础：归入综述） |

### Joglekar et al. 2004

A. P. Joglekar, H. Liu, E. Meyhöfer, G. Mourou, A. J. Hunt. **Optics at critical intensity: Applications to nanomorphing**. PNAS 101, 5856–5861. [DOI](https://doi.org/10.1073/pnas.0307470101)

| | |
|---|---|
| 研究方向 | 阈值效应亚衍射加工 |
| 创新点 | 利用 fs 临界强度的确定性阈值，只让光斑峰顶越过阈值，加工出数十纳米级亚衍射结构，并认为此时 Zener（隧穿）电离主导。 |
| 局限性 | 特征尺寸对能量极敏感，工艺窗口窄；尺寸随能量应按光斑形状平滑增长。 |
| 与 Li 2022 的关系 | 原文 10 nm 的最自然替代解释。本综述检验：在空气 \|Ez\|² 上用固定阈值标定 100 nJ→10 nm，预测 160 nJ 孔径 259 nm，而实测 45 nm——简单阈值模型解释不了。 |
| 关系 | ← Lenzner et al. 1998（方法继承：阈值切光斑）<br>→ Li, Allegre & Li 2022（竞争/对照：竞争解释：阈值效应）<br>→ 本综述 2026（方法继承：阈值检验） |

### Rethfeld 2004

B. Rethfeld. **Unified model for the free-electron avalanche in laser-irradiated dielectrics**. Phys. Rev. Lett. 92, 187401. [DOI](https://doi.org/10.1103/PhysRevLett.92.187401)

| | |
|---|---|
| 研究方向 | 电子激发动力学 |
| 创新点 | 多速率方程（MRE）模型，跟踪导带电子逐级加热，修正了雪崩电离的瞬时近似。 |
| 局限性 | 零维、空间均匀；需与场传播耦合才能用于纳米焦点。 |
| 与 Li 2022 的关系 | 本综述仿真路线中电子密度演化的候选模块。 |
| 关系 | ← Stuart et al. 1996（理论基础：雪崩模型细化）<br>→ 本综述 2026（方法继承：仿真模块） |

### Gattass & Mazur 2008

R. R. Gattass, E. Mazur. **Femtosecond laser micromachining in transparent materials**. Nature Photonics 2, 219–225. [DOI](https://doi.org/10.1038/nphoton.2008.47)

| | |
|---|---|
| 研究方向 | 综述 |
| 创新点 | 综述透明材料内 fs 非线性吸收、能量沉积与改性的物理图像与应用。 |
| 局限性 | 以体内改性和微米尺度为主。 |
| 与 Li 2022 的关系 | 非线性吸收把能量局域到焦点的背景框架。 |
| 关系 | ← Lenzner et al. 1998（理论基础：归入综述）<br>→ Li, Allegre & Li 2022（理论基础：非线性吸收背景） |

## 矢量聚焦光学

*纵向场从哪里来：高 NA 矢量衍射与径向偏振*

### Richards & Wolf 1959

B. Richards, E. Wolf. **Electromagnetic diffraction in optical systems. II. Structure of the image field in an aplanatic system**. Proc. R. Soc. Lond. A 253, 358–379. [DOI](https://doi.org/10.1098/rspa.1959.0200)

| | |
|---|---|
| 研究方向 | 矢量衍射理论 |
| 创新点 | 首次给出满足麦克斯韦方程的高 NA 齐明系统焦场矢量积分，证明强聚焦时焦点存在不可忽略的纵向分量。 |
| 局限性 | 假设理想齐明透镜、德拜近似与均匀介质，不含界面、像差和材料响应。 |
| 与 Li 2022 的关系 | 本文与原文焦场计算的数学基础；纵向场是斜入射横波的叠加而非纵波，正源于此框架。 |
| 关系 | → Youngworth & Brown 2000（理论基础：矢量衍射积分）<br>→ Török & Varga 1997（理论基础：推广到界面）<br>→ Quabis et al. 2000（理论基础：矢量衍射积分） |

### Török & Varga 1997

P. Török, P. Varga. **Electromagnetic diffraction of light focused through a stratified medium**. Applied Optics 36, 2305–2312. [DOI](https://doi.org/10.1364/AO.36.002305)

| | |
|---|---|
| 研究方向 | 界面矢量聚焦 |
| 创新点 | 把 Török 等 1995 年的单界面矢量衍射理论推广到多层分层介质，逐角谱分量施加多层菲涅耳透射/反射系数。 |
| 局限性 | 线性、冷态介质；不包含激发后介电常数随时间变化的反馈。 |
| 与 Li 2022 的关系 | 本综述用它（单层空气–蓝宝石界面特例）计算透射进蓝宝石后的场：轴上场仅为空气值的 0.28 倍，总场峰值移到 r≈165 nm 圆环——原文未做这一步。 |
| 关系 | ← Richards & Wolf 1959（理论基础：推广到界面）<br>→ 本综述 2026（方法继承：晶内场计算） |

### Youngworth & Brown 2000

K. S. Youngworth, T. G. Brown. **Focusing of high numerical aperture cylindrical-vector beams**. Optics Express 7, 77–87. [DOI](https://doi.org/10.1364/OE.7.000077)

| | |
|---|---|
| 研究方向 | 柱矢量光束聚焦 |
| 创新点 | 系统计算径向/角向偏振柱矢量光束的高 NA 焦场，给出径向偏振焦点由纵向分量主导的条件。 |
| 局限性 | 纯理论；未讨论与材料的相互作用和功率归一化下的绝对场强。 |
| 与 Li 2022 的关系 | 原文“高纯度纵向场”设计的直接理论来源。 |
| 关系 | ← Richards & Wolf 1959（理论基础：矢量衍射积分）<br>→ Zhan 2009（理论基础：归入综述）<br>→ Li, Allegre & Li 2022（理论基础：纵向场纯度设计） |

### Quabis et al. 2000

S. Quabis, R. Dorn, M. Eberler, O. Glöckl, G. Leuchs. **Focusing light to a tighter spot**. Optics Communications 179, 1–7. [DOI](https://doi.org/10.1016/S0030-4018(99)00729-4)

| | |
|---|---|
| 研究方向 | 超衍射紧聚焦 |
| 创新点 | 提出径向偏振加环形光瞳可使纵向分量光斑小于常规线偏振聚焦。 |
| 局限性 | 环形光瞳以牺牲旁瓣能量为代价换取主瓣变窄；以理论为主。 |
| 与 Li 2022 的关系 | 原文“细环 + 径向偏振 → 小光斑”路线的思想起点；本综述算出主瓣只占 4.4% 功率，正是该代价的量化。 |
| 关系 | → Dorn et al. 2003（实验验证：实验验证紧聚焦）<br>→ Li, Allegre & Li 2022（方法继承：细环径向偏振）<br>← Richards & Wolf 1959（理论基础：矢量衍射积分）<br>→ Wang et al. 2008（方法继承：环形光瞳→相位板） |

### Dorn et al. 2003

R. Dorn, S. Quabis, G. Leuchs. **Sharper focus for a radially polarized light beam**. Phys. Rev. Lett. 91, 233901. [DOI](https://doi.org/10.1103/PhysRevLett.91.233901)

| | |
|---|---|
| 研究方向 | 紧聚焦实验验证 |
| 创新点 | 环形光瞳 + NA 0.9 聚焦径向偏振光，刀口法测得总电能量密度光斑面积约 0.16λ²（线偏振 0.26λ²），小光斑由轴上纵向分量主导。 |
| 局限性 | 测量的是焦点电能量密度分布，不涉及加工；刀口扫描对纵向/横向分量的响应差异需特殊处理。 |
| 与 Li 2022 的关系 | 证明紧聚焦纵向光斑可被实验实现；原文的 λ/80 加工尺寸远小于这一光学光斑（~0.4λ），差距需材料机制解释。 |
| 关系 | ← Quabis et al. 2000（实验验证：实验验证紧聚焦）<br>→ Wang et al. 2008（后续发展：紧聚焦纵向场实验前导）<br>→ Hnatovsky et al. 2011（理论基础：纵向焦场实验前导）<br>→ Zhan 2009（理论基础：归入综述） |

### Wang et al. 2008

H. Wang, L. Shi, B. Luk'yanchuk, C. Sheppard, C. T. Chong. **Creation of a needle of longitudinally polarized light in vacuum using binary optics**. Nature Photonics 2, 501–505. [DOI](https://doi.org/10.1038/nphoton.2008.127)

| | |
|---|---|
| 研究方向 | 纵向光针设计 |
| 创新点 | 用二元相位板配合径向偏振光产生约 4λ 长、0.43λ 宽、纯度高的纵向偏振“光针”。 |
| 局限性 | 数值设计为主，未在材料中验证；光针长度与界面透射后的有效深度不同。 |
| 与 Li 2022 的关系 | 原文“长焦深纵向场 → 高深宽比孔”论点的光学前身；本综述指出光针长度本身不能预测孔深。 |
| 关系 | ← Dorn et al. 2003（后续发展：紧聚焦纵向场实验前导）<br>→ Li, Allegre & Li 2022（方法继承：长焦深纵向场）<br>← Quabis et al. 2000（方法继承：环形光瞳→相位板）<br>→ Zhan 2009（理论基础：归入综述） |

### Zhan 2009

Q. Zhan. **Cylindrical vector beams: from mathematical concepts to applications**. Advances in Optics and Photonics 1, 1–57. [DOI](https://doi.org/10.1364/AOP.1.000001)

| | |
|---|---|
| 研究方向 | 综述 |
| 创新点 | 柱矢量光束的系统综述：产生方法、聚焦特性及在显微、加工、捕获中的应用。 |
| 局限性 | 综述性质，加工部分以概念为主，未讨论 10 nm 尺度机理。 |
| 与 Li 2022 的关系 | 原文产生径向偏振光（S 波片等）与入瞳整形的工具箱背景。 |
| 关系 | ← Youngworth & Brown 2000（理论基础：归入综述）<br>→ Li, Allegre & Li 2022（方法继承：光束产生）<br>← Dorn et al. 2003（理论基础：归入综述）<br>← Wang et al. 2008（理论基础：归入综述） |

## 偏振调控加工

*把偏振/结构光用于材料加工*

### Niziev & Nesterov 1999

V. G. Niziev, A. V. Nesterov. **Influence of beam polarization on laser cutting efficiency**. J. Phys. D: Appl. Phys. 32, 1455–1461. [DOI](https://doi.org/10.1088/0022-3727/32/13/304)

| | |
|---|---|
| 研究方向 | 偏振依赖吸收 / 宏观切割 |
| 创新点 | 指出径向偏振使切口侧壁对光均呈 p 偏振、吸收更高，切割效率可显著提升。 |
| 局限性 | CO₂ 激光宏观切割，菲涅耳吸收模型，与纳米尺度非线性激发无直接对应。 |
| 与 Li 2022 的关系 | “径向偏振 = 处处 p 偏振”的加工先例；本综述同样指出细环各角谱对样品均为 p 偏振、透射率 95.6–99.7%。 |
| 关系 | → Hnatovsky et al. 2011（理论基础：径向偏振加工先例）<br>→ 本综述 2026（理论基础：全角谱 p 偏振透射）<br>→ Meier et al. 2007（实验验证：脉冲加工实验） |

### Meier et al. 2007 🅰

M. Meier, V. Romano, T. Feurer. **Material processing with pulsed radially and azimuthally polarized laser radiation**. Appl. Phys. A 86, 329–334. [DOI](https://doi.org/10.1007/s00339-006-3784-9)

| | |
|---|---|
| 研究方向 | 柱矢量脉冲加工 |
| 创新点 | 用脉冲径向/角向偏振激光在金属上做钻孔与切割对照实验，验证偏振态对加工效率的影响。 |
| 局限性 | 纳秒级脉冲、微米尺度，热烧蚀与孔壁菲涅耳吸收为主，不涉及飞秒非线性与纳米尺度纵向场。 |
| 与 Li 2022 的关系 | 把 Niziev 的偏振吸收理论推进到脉冲加工实验，是通向 Hnatovsky 与原文的实验桥梁。 |
| 关系 | ← Niziev & Nesterov 1999（实验验证：脉冲加工实验）<br>→ Hnatovsky et al. 2011（方法继承：柱矢量脉冲加工） |

### Hnatovsky et al. 2011

C. Hnatovsky, V. Shvedov, W. Krolikowski, A. Rode. **Revealing local field structure of focused ultrashort pulses**. Phys. Rev. Lett. 106, 123901. [DOI](https://doi.org/10.1103/PhysRevLett.106.123901)

| | |
|---|---|
| 研究方向 | 以烧蚀作场探针 |
| 创新点 | 用飞秒烧蚀形貌直接“显影”焦点处各偏振分量的局域场结构，显示纵向场可以单独驱动烧蚀。 |
| 局限性 | 特征尺寸在数百纳米量级；烧蚀阈值与场分量的映射仍是唯象的。 |
| 与 Li 2022 的关系 | 与原文最接近的前作：纵向场可加工的实验证据；但未达 10 nm，也未解释深孔。 |
| 关系 | ← Niziev & Nesterov 1999（理论基础：径向偏振加工先例）<br>→ Li, Allegre & Li 2022（方法继承：纵向场可烧蚀）<br>← Dorn et al. 2003（理论基础：纵向焦场实验前导）<br>← Meier et al. 2007（方法继承：柱矢量脉冲加工） |

### Gan et al. 2013 🅰

Z. Gan, Y. Cao, R. A. Evans, M. Gu. **Three-dimensional deep sub-diffraction optical beam lithography with 9 nm feature size**. Nature Communications 4, 2061. [DOI](https://doi.org/10.1038/ncomms3061)

| | |
|---|---|
| 研究方向 | STED 式双光束超分辨光刻 |
| 创新点 | 借鉴 STED：激发光 + 环形抑制光双光束光聚合抑制，远场三维直写出 9 nm 特征。 |
| 局限性 | 需专用光敏树脂与双光束精密套准，属光化学过程，不能直接用于蓝宝石、金属的烧蚀去除。 |
| 与 Li 2022 的关系 | 远场 ~10 nm 激光加工的标杆对照：区分“双光束光化学抑制”与原文“单光束纵向场烧蚀”。 |
| 关系 | → Li, Allegre & Li 2022（竞争/对照：对照：STED 式 9 nm 光刻） |

### Li Z.-Z. et al. 2020 (O-FIB) 🅰

Z.-Z. Li, L. Wang, H. Fan, Y.-H. Yu, Q.-D. Chen, S. Juodkazis, H.-B. Sun. **O-FIB: far-field-induced near-field breakdown for direct nanowriting in an atmospheric environment**. Light: Science & Applications 9, 41. [DOI](https://doi.org/10.1038/s41377-020-0275-2)

| | |
|---|---|
| 研究方向 | 远场诱导近场纳米直写 |
| 创新点 | 空气、远场飞秒激光先诱导纳米种子，再借偏振调控其近场增强，实现“远场诱导近场击穿”，在蓝宝石等硬脆材料上直写约 20 nm 级纳米沟槽。 |
| 局限性 | 依赖初始种子和多脉冲近场反馈演化，与单脉冲直接打孔不同；加工方向受偏振约束。 |
| 与 Li 2022 的关系 | 同刊、同材料、同在空气远场达到十几到二十纳米的最直接竞争路线；它明确依靠近场/等离子体反馈，呼应本综述的脉冲内反馈假设。 |
| 关系 | → Li, Allegre & Li 2022（竞争/对照：竞争路线：远场诱导近场）<br>→ 本综述 2026（方法继承：对照反馈假设） |

### ⭐ Li, Allegre & Li 2022

Z. Li, O. Allegre, L. Li. **Realising high aspect ratio 10 nm feature size in laser materials processing in air at 800 nm wavelength in the far-field by creating a high purity longitudinal light field at focus**. Light: Science & Applications 11, 339. [DOI](https://doi.org/10.1038/s41377-022-00962-x)

| | |
|---|---|
| 研究方向 | 远场超分辨激光纳米加工 |
| 创新点 | 800 nm、100 fs、空气、远场：0.90–0.95 NA 细环（高斯入瞳 β=1）+ 径向偏振 + 0.95 NA 物镜，模型纵向场纯度 94.7%（全孔径仅 73.4%）；在蓝宝石上单脉冲加工出俯视孔口最小约 10 nm（λ/80）、截面深达 700 nm 以上的孔，铜上约 40 nm。 |
| 局限性 | 机理（“抽电子 + 库仑爆炸”）缺直接证据；场强用束腰近似（偏高约 3.7 倍）并与库仑爆炸准静电阈值直接比较；只算空气焦场、未算晶内场；孔径随能量的变化不符合固定阈值模型；10 nm 来自俯视孔口，截面与能量沉积宽度不同。 |
| 与 Li 2022 的关系 | 本网络的中心节点。 |
| 关系 | ← Youngworth & Brown 2000（理论基础：纵向场纯度设计）<br>← Quabis et al. 2000（方法继承：细环径向偏振）<br>← Wang et al. 2008（方法继承：长焦深纵向场）<br>← Zhan 2009（方法继承：光束产生）<br>← Hnatovsky et al. 2011（方法继承：纵向场可烧蚀）<br>→ Chen et al. 2026（后续发展：相位调制调尺寸）<br>← Joglekar et al. 2004（竞争/对照：竞争解释：阈值效应）<br>← Stoian et al. 2002（理论基础：库仑爆炸论据）<br>← Gamaly et al. 2006（竞争/对照：竞争解释：微爆炸）<br>← Bhuyan et al. 2010（竞争/对照：对照：深孔路线）<br>→ 本综述 2026（批判检验：被批判性复现）<br>← Malinauskas et al. 2016（理论基础：领域背景）<br>← Gattass & Mazur 2008（理论基础：非线性吸收背景）<br>← Li Z.-Z. et al. 2020 (O-FIB)（竞争/对照：竞争路线：远场诱导近场）<br>← Gan et al. 2013（竞争/对照：对照：STED 式 9 nm 光刻）<br>← Bhardwaj et al. 2006（竞争/对照：竞争机制：等离子体局域化）<br>← Rapp et al. 2016（竞争/对照：对照：蓝宝石深通道） |

### Chen et al. 2026

B. Chen, X. Li, Y. Lu, X. Chen, Y. Yuan, X. Li, L. Jiang. **Dynamic feature-size tuning in femtosecond-laser nanofabrication with phase-modulated radially polarized beams**. PhotoniX 7, 71. [DOI](https://doi.org/10.1186/s43074-026-00281-z)

| | |
|---|---|
| 研究方向 | 结构光调控加工尺寸 |
| 创新点 | 在径向偏振光入瞳加二元相位调制，把光场结构参数作为调节尺寸的主动维度：单脉冲特征尺寸约 50–250 nm 可控，优化相位与能量窗口下下限达 14 nm（λ/57）；纳米孔阵列/光栅可扩展到厘米级面积。 |
| 局限性 | 本网络只核实了摘要：作者把极限尺寸归因于焦场重塑 + 隧穿电离主导的非线性响应 + 阈值选择；材料、深宽比和定量论证待读全文。大面积加工时尺寸回到百纳米级。 |
| 与 Li 2022 的关系 | 引用原文的直接后续：沿“入瞳工程控制尺寸”方向延伸；且明确把小尺寸归因于阈值选择，与本综述对 Joglekar 式阈值效应的讨论直接相关。 |
| 关系 | ← Li, Allegre & Li 2022（后续发展：相位调制调尺寸） |

## 数据与边界

*材料常数、强场极限与领域综述*

### Schwinger 1951

J. Schwinger. **On gauge invariance and vacuum polarization**. Phys. Rev. 82, 664–679. [DOI](https://doi.org/10.1103/PhysRev.82.664)

| | |
|---|---|
| 研究方向 | 量子电动力学 |
| 创新点 | 给出真空对产生的临界场（约 1.3×10¹⁸ V/m）。 |
| 局限性 | — |
| 与 Li 2022 的关系 | 量级边界：实验场强 ~10¹⁰ V/m 比 Schwinger 场低 8 个数量级，QED 效应可排除。 |
| 关系 | → 本综述 2026（理论基础：QED 上界） |

### Johnson & Christy 1972

P. B. Johnson, R. W. Christy. **Optical constants of the noble metals**. Phys. Rev. B 6, 4370–4379. [DOI](https://doi.org/10.1103/PhysRevB.6.4370)

| | |
|---|---|
| 研究方向 | 材料光学常数 |
| 创新点 | 测量 Cu、Ag、Au 的光学常数，成为最常用的数据集之一。 |
| 局限性 | 室温、冷态；不反映强激发下的瞬态介电常数。 |
| 与 Li 2022 的关系 | 铜样品透射/吸收计算的输入。 |
| 关系 | → 本综述 2026（方法继承：铜光学常数） |

### Malinauskas et al. 2016

M. Malinauskas, A. Žukauskas, S. Hasegawa, Y. Hayasaki, V. Mizeikis, R. Buividas, S. Juodkazis. **Ultrafast laser processing of materials: from science to industry**. Light: Science & Applications 5, e16133. [DOI](https://doi.org/10.1038/lsa.2016.133)

| | |
|---|---|
| 研究方向 | 综述 |
| 创新点 | 超快激光加工从机理到工业应用的全景综述。 |
| 局限性 | 综述性质。 |
| 与 Li 2022 的关系 | 原文所在领域的整体背景。 |
| 关系 | → Li, Allegre & Li 2022（理论基础：领域背景） |

### 本综述 2026

Claude & Codex（Antigravity 润色）. **纵向光场激光纳米加工的机理分析（GitHub: longitudinal-field-review）**. GitHub 公开仓库. [链接](https://github.com/zkx1234567/longitudinal-field-review)

| | |
|---|---|
| 研究方向 | 机理分析与仿真验证 |
| 创新点 | 复现原文表 2 全部纯度；精确功率归一化场强；首次计算透射进蓝宝石后的晶内场（轴上 0.28 倍、r≈165 nm 环峰）；用固定阈值检验证伪简单阈值解释。 |
| 局限性 | 线性冷态光学模型；未做等离子体反馈、电子动力学与去除的多物理场仿真；未经同行评议。 |
| 与 Li 2022 的关系 | 对中心论文的批判性分析。 |
| 关系 | ← Li, Allegre & Li 2022（批判检验：被批判性复现）<br>← Török & Varga 1997（方法继承：晶内场计算）<br>← Keldysh 1965（方法继承：γ_s 判区）<br>← Joglekar et al. 2004（方法继承：阈值检验）<br>← Ardaneh et al. 2022（方法继承：假设 H1/H4）<br>← Rethfeld 2004（方法继承：仿真模块）<br>← Zhigilei et al. 2009（方法继承：去除模块）<br>← Schwinger 1951（理论基础：QED 上界）<br>← Johnson & Christy 1972（方法继承：铜光学常数）<br>← Brunel 1987（理论基础：检验真空加热条件）<br>← Bulgakova et al. 2004（理论基础：质疑铜上库仑爆炸）<br>← Niziev & Nesterov 1999（理论基础：全角谱 p 偏振透射）<br>← Stoian et al. 2002（理论基础：检验准静电阈值）<br>← Gamaly et al. 2006（理论基础：微爆通道假设）<br>← Bhuyan et al. 2010（方法继承：光针深度对照）<br>← Li Z.-Z. et al. 2020 (O-FIB)（方法继承：对照反馈假设） |

## 吸收与等离子体

*法向场的共振/真空加热与亚波长等离子体*

### Brunel 1987

F. Brunel. **Not-so-resonant, resonant absorption**. Phys. Rev. Lett. 59, 52–55. [DOI](https://doi.org/10.1103/PhysRevLett.59.52)

| | |
|---|---|
| 研究方向 | 法向场吸收机制 |
| 创新点 | 陡峭等离子体界面上，垂直表面的电场分量把电子拉出再推回，实现高效“真空加热”吸收。 |
| 局限性 | 针对高强度激光–等离子体（远高于本实验强度）；需要已形成陡峭等离子体界面。 |
| 与 Li 2022 的关系 | 法向（纵向）场与横向场在吸收机制上的根本区别之一；本综述讨论其在 10¹⁰ V/m 量级能否起作用。 |
| 关系 | → Ardaneh et al. 2022（理论基础：法向场/等离子体吸收）<br>→ 本综述 2026（理论基础：检验真空加热条件）<br>→ Bhardwaj et al. 2006（理论基础：界面场吸收） |

### Bhardwaj et al. 2006 🅰

V. R. Bhardwaj, E. Simova, P. P. Rajeev, C. Hnatovsky, R. S. Taylor, D. M. Rayner, P. B. Corkum. **Optically produced arrays of planar nanostructures inside fused silica**. Phys. Rev. Lett. 96, 057404. [DOI](https://doi.org/10.1103/PhysRevLett.96.057404)

| | |
|---|---|
| 研究方向 | 电介质纳米等离子体场增强 |
| 创新点 | 提出电介质内亚波长纳米等离子体在边界产生局域场增强、自我锐化并演化成周期纳米平面的机制。 |
| 局限性 | 针对多脉冲累积的体内自组织纳米光栅；对单脉冲表面纳米孔的适用性需瞬态麦克斯韦–等离子体模拟检验。 |
| 与 Li 2022 的关系 | “等离子体局域场增强把能量沉积压到远小于光斑”机制的经典源头，连接 Brunel 与 Ardaneh。 |
| 关系 | → Ardaneh et al. 2022（理论基础：纳米等离子体场增强）<br>← Brunel 1987（理论基础：界面场吸收）<br>→ Li, Allegre & Li 2022（竞争/对照：竞争机制：等离子体局域化） |

### Ardaneh et al. 2022

K. Ardaneh, R. Meyer, M. Hassan, R. Giust, B. Morel, A. Couairon, G. Bonnaud, F. Courvoisier. **Femtosecond laser-induced sub-wavelength plasma inside dielectrics: I. Field enhancement**. Physics of Plasmas 29, 072715. [DOI](https://doi.org/10.1063/5.0086708)

| | |
|---|---|
| 研究方向 | 亚波长等离子体场增强 |
| 创新点 | PIC 模拟显示电介质内亚波长等离子体在介电常数近零处产生强烈局域场增强。 |
| 局限性 | 针对体内 Bessel 光束情形；与表面纵向场的几何不同。 |
| 与 Li 2022 的关系 | “脉冲内等离子体反馈把吸收局域到远小于光斑”的候选机制；本综述列为待检验假设 H1/H4。 |
| 关系 | ← Brunel 1987（理论基础：法向场/等离子体吸收）<br>→ 本综述 2026（方法继承：假设 H1/H4）<br>← Bhuyan et al. 2010（方法继承：Bessel 通道模拟对象）<br>← Bhardwaj et al. 2006（理论基础：纳米等离子体场增强）<br>← Rapp et al. 2016（方法继承：Bessel 等离子体） |

## 能量弛豫与去除

*电子能量如何变成材料去除*

### Anisimov et al. 1974

S. I. Anisimov, B. L. Kapeliovich, T. L. Perel'man. **Electron emission from metal surfaces exposed to ultrashort laser pulses**. Sov. Phys. JETP 39, 375–377. —

| | |
|---|---|
| 研究方向 | 非平衡能量弛豫 |
| 创新点 | 提出双温模型（TTM），电子与晶格分别有温度并通过耦合常数交换能量。 |
| 局限性 | 连续介质、局域平衡假设；纳米尺度和电介质需要扩展。 |
| 与 Li 2022 的关系 | 铜样品结果与蓝宝石激发后的能量转移都需要 TTM 类描述。 |
| 关系 | → Chichkov et al. 1996（理论基础：双温模型）<br>→ Zhigilei et al. 2009（方法继承：TTM-MD） |

### Chichkov et al. 1996

B. N. Chichkov, C. Momma, S. Nolte, F. von Alvensleben, A. Tünnermann. **Femtosecond, picosecond and nanosecond laser ablation of solids**. Appl. Phys. A 63, 109–115. [DOI](https://doi.org/10.1007/BF01567637)

| | |
|---|---|
| 研究方向 | 超快烧蚀 |
| 创新点 | 对比不同脉宽烧蚀，说明 fs 脉冲热影响区极小、近“冷”烧蚀。 |
| 局限性 | 微米尺度、宏观模型。 |
| 与 Li 2022 的关系 | fs 加工可做精细结构的一般性前提。 |
| 关系 | ← Anisimov et al. 1974（理论基础：双温模型）<br>→ Stoian et al. 2002（理论基础：fs 烧蚀机制）<br>→ Zhigilei et al. 2009（理论基础：金属超快烧蚀） |

### Stoian et al. 2002

R. Stoian, A. Rosenfeld, D. Ashkenasi, I. V. Hertel, N. M. Bulgakova, E. E. B. Campbell. **Surface charging and impulsive ion ejection during ultrashort pulsed laser ablation**. Phys. Rev. Lett. 88, 097603. [DOI](https://doi.org/10.1103/PhysRevLett.88.097603)

| | |
|---|---|
| 研究方向 | 库仑爆炸 |
| 创新点 | 飞行时间谱测得蓝宝石等电介质低通量烧蚀时的高速离子，证据指向表面充电引起的库仑爆炸。 |
| 局限性 | 库仑爆炸只在近阈值、表面几个纳米内起主导，难以单独解释深孔。 |
| 与 Li 2022 的关系 | 原文“抽电子 + 库仑爆炸”机制的主要依据；本综述指出原文把入射光频场与其准静电阈值直接比较不成立。 |
| 关系 | ← Chichkov et al. 1996（理论基础：fs 烧蚀机制）<br>→ Bulgakova et al. 2004（理论基础：表面充电建模）<br>→ Li, Allegre & Li 2022（理论基础：库仑爆炸论据）<br>→ 本综述 2026（理论基础：检验准静电阈值） |

### Bulgakova et al. 2004

N. M. Bulgakova, R. Stoian, A. Rosenfeld, I. V. Hertel, E. E. B. Campbell. **Electronic transport and consequences for material removal in ultrafast pulsed laser ablation of materials**. Phys. Rev. B 69, 054102. [DOI](https://doi.org/10.1103/PhysRevB.69.054102)

| | |
|---|---|
| 研究方向 | 表面充电动力学 |
| 创新点 | 建模电子输运与表面电荷积累，说明电介质易发生库仑爆炸而金属因电荷快速中和而难以发生。 |
| 局限性 | 一维模型；纳米焦点的侧向电荷扩散未包含。 |
| 与 Li 2022 的关系 | 直接挑战原文在铜上也用库仑爆炸解释的做法。 |
| 关系 | ← Stoian et al. 2002（理论基础：表面充电建模）<br>→ 本综述 2026（理论基础：质疑铜上库仑爆炸） |

### Gamaly et al. 2006

E. G. Gamaly, S. Juodkazis, K. Nishimura, H. Misawa, B. Luther-Davies, L. Hallo, P. Nicolai, V. T. Tikhonchuk. **Laser-matter interaction in the bulk of a transparent solid: Confined microexplosion and void formation**. Phys. Rev. B 73, 214101. [DOI](https://doi.org/10.1103/PhysRevB.73.214101)

| | |
|---|---|
| 研究方向 | 受限微爆炸 |
| 创新点 | 在蓝宝石内部紧聚焦，能量沉积产生超高压“受限微爆炸”并形成空洞。 |
| 局限性 | 体内聚焦；空洞尺寸为亚微米，非 10 nm。 |
| 与 Li 2022 的关系 | 同为蓝宝石：提供与库仑爆炸竞争的热力学去除通道。 |
| 关系 | → Li, Allegre & Li 2022（竞争/对照：竞争解释：微爆炸）<br>→ 本综述 2026（理论基础：微爆通道假设）<br>→ Rapp et al. 2016（理论基础：受限微爆机理） |

### Zhigilei et al. 2009

L. V. Zhigilei, Z. Lin, D. S. Ivanov. **Atomistic modeling of short pulse laser ablation of metals: Connections between melting, spallation, and phase explosion**. J. Phys. Chem. C 113, 11892–11906. [DOI](https://doi.org/10.1021/jp902294m)

| | |
|---|---|
| 研究方向 | 原子尺度烧蚀模拟 |
| 创新点 | TTM-MD 耦合模拟金属超快烧蚀，区分熔化、层裂与相爆炸三种去除机制。 |
| 局限性 | 金属；计算量大，对应的光斑通常远大于 10 nm。 |
| 与 Li 2022 的关系 | 本综述仿真路线中材料去除阶段（尤其铜）的方法参考。 |
| 关系 | ← Anisimov et al. 1974（方法继承：TTM-MD）<br>→ 本综述 2026（方法继承：去除模块）<br>← Chichkov et al. 1996（理论基础：金属超快烧蚀） |

## 高深宽比纳米孔

*长焦深光针与亚微米深孔*

### Bhuyan et al. 2010

M. K. Bhuyan, F. Courvoisier, P.-A. Lacourt, M. Jacquot, R. Salut, L. Furfaro, J. M. Dudley. **High aspect ratio nanochannel machining using single shot femtosecond Bessel beams**. Appl. Phys. Lett. 97, 081102. [DOI](https://doi.org/10.1063/1.3479419)

| | |
|---|---|
| 研究方向 | 长焦深光束深孔 |
| 创新点 | 单发 fs Bessel 光束在玻璃中加工出高深宽比纳米通道。 |
| 局限性 | 通道直径数百纳米；Bessel 旁瓣带走大量能量。 |
| 与 Li 2022 的关系 | 高深宽比孔的另一路线；与原文对照可区分“光针长度”和“材料自聚焦/通道化”对孔深的贡献。 |
| 关系 | → Li, Allegre & Li 2022（竞争/对照：对照：深孔路线）<br>→ Ardaneh et al. 2022（方法继承：Bessel 通道模拟对象）<br>→ 本综述 2026（方法继承：光针深度对照）<br>→ Rapp et al. 2016（后续发展：玻璃→蓝宝石） |

### Rapp et al. 2016 🅰

L. Rapp, R. Meyer, R. Giust, L. Furfaro, M. Jacquot, P.-A. Lacourt, J. M. Dudley, F. Courvoisier. **High aspect ratio micro-explosions in the bulk of sapphire generated by femtosecond Bessel beams**. Scientific Reports 6, 34286. [DOI](https://doi.org/10.1038/srep34286)

| | |
|---|---|
| 研究方向 | 蓝宝石高深宽比微爆通道 |
| 创新点 | 单发飞秒 Bessel 光束在蓝宝石体内产生高深宽比的细长受限微爆空腔，把微爆成腔从近球形推进到一维通道。 |
| 局限性 | 体内聚焦、微焦级能量，空腔直径数百纳米量级；与表面开口孔的排料条件不同。 |
| 与 Li 2022 的关系 | 同为单脉冲、蓝宝石、高深宽比：与原文深孔最贴近的材料与几何对照。 |
| 关系 | ← Bhuyan et al. 2010（后续发展：玻璃→蓝宝石）<br>← Gamaly et al. 2006（理论基础：受限微爆机理）<br>→ Ardaneh et al. 2022（方法继承：Bessel 等离子体）<br>→ Li, Allegre & Li 2022（竞争/对照：对照：蓝宝石深通道） |

## 全部关系

| 来源 | 关系 | 目标 | 说明 |
|---|---|---|---|
| Richards & Wolf 1959 | 理论基础 | Youngworth & Brown 2000 | 矢量衍射积分 |
| Richards & Wolf 1959 | 理论基础 | Török & Varga 1997 | 推广到界面 |
| Quabis et al. 2000 | 实验验证 | Dorn et al. 2003 | 实验验证紧聚焦 |
| Dorn et al. 2003 | 后续发展 | Wang et al. 2008 | 紧聚焦纵向场实验前导 |
| Youngworth & Brown 2000 | 理论基础 | Zhan 2009 | 归入综述 |
| Youngworth & Brown 2000 | 理论基础 | Li, Allegre & Li 2022 | 纵向场纯度设计 |
| Quabis et al. 2000 | 方法继承 | Li, Allegre & Li 2022 | 细环径向偏振 |
| Wang et al. 2008 | 方法继承 | Li, Allegre & Li 2022 | 长焦深纵向场 |
| Zhan 2009 | 方法继承 | Li, Allegre & Li 2022 | 光束产生 |
| Niziev & Nesterov 1999 | 理论基础 | Hnatovsky et al. 2011 | 径向偏振加工先例 |
| Hnatovsky et al. 2011 | 方法继承 | Li, Allegre & Li 2022 | 纵向场可烧蚀 |
| Li, Allegre & Li 2022 | 后续发展 | Chen et al. 2026 | 相位调制调尺寸 |
| Keldysh 1965 | 理论基础 | Stuart et al. 1996 | 光电离速率 |
| Stuart et al. 1996 | 实验验证 | Lenzner et al. 1998 | 阈值确定性 |
| Lenzner et al. 1998 | 方法继承 | Joglekar et al. 2004 | 阈值切光斑 |
| Stuart et al. 1996 | 理论基础 | Rethfeld 2004 | 雪崩模型细化 |
| Lenzner et al. 1998 | 理论基础 | Gattass & Mazur 2008 | 归入综述 |
| Joglekar et al. 2004 | 竞争/对照 | Li, Allegre & Li 2022 | 竞争解释：阈值效应 |
| Brunel 1987 | 理论基础 | Ardaneh et al. 2022 | 法向场/等离子体吸收 |
| Anisimov et al. 1974 | 理论基础 | Chichkov et al. 1996 | 双温模型 |
| Chichkov et al. 1996 | 理论基础 | Stoian et al. 2002 | fs 烧蚀机制 |
| Stoian et al. 2002 | 理论基础 | Bulgakova et al. 2004 | 表面充电建模 |
| Anisimov et al. 1974 | 方法继承 | Zhigilei et al. 2009 | TTM-MD |
| Stoian et al. 2002 | 理论基础 | Li, Allegre & Li 2022 | 库仑爆炸论据 |
| Gamaly et al. 2006 | 竞争/对照 | Li, Allegre & Li 2022 | 竞争解释：微爆炸 |
| Bhuyan et al. 2010 | 竞争/对照 | Li, Allegre & Li 2022 | 对照：深孔路线 |
| Li, Allegre & Li 2022 | 批判检验 | 本综述 2026 | 被批判性复现 |
| Török & Varga 1997 | 方法继承 | 本综述 2026 | 晶内场计算 |
| Keldysh 1965 | 方法继承 | 本综述 2026 | γ_s 判区 |
| Joglekar et al. 2004 | 方法继承 | 本综述 2026 | 阈值检验 |
| Ardaneh et al. 2022 | 方法继承 | 本综述 2026 | 假设 H1/H4 |
| Rethfeld 2004 | 方法继承 | 本综述 2026 | 仿真模块 |
| Zhigilei et al. 2009 | 方法继承 | 本综述 2026 | 去除模块 |
| Schwinger 1951 | 理论基础 | 本综述 2026 | QED 上界 |
| Johnson & Christy 1972 | 方法继承 | 本综述 2026 | 铜光学常数 |
| Malinauskas et al. 2016 | 理论基础 | Li, Allegre & Li 2022 | 领域背景 |
| Gattass & Mazur 2008 | 理论基础 | Li, Allegre & Li 2022 | 非线性吸收背景 |
| Richards & Wolf 1959 | 理论基础 | Quabis et al. 2000 | 矢量衍射积分 |
| Brunel 1987 | 理论基础 | 本综述 2026 | 检验真空加热条件 |
| Bulgakova et al. 2004 | 理论基础 | 本综述 2026 | 质疑铜上库仑爆炸 |
| Quabis et al. 2000 | 方法继承 | Wang et al. 2008 | 环形光瞳→相位板 |
| Dorn et al. 2003 | 理论基础 | Hnatovsky et al. 2011 | 纵向焦场实验前导 |
| Dorn et al. 2003 | 理论基础 | Zhan 2009 | 归入综述 |
| Wang et al. 2008 | 理论基础 | Zhan 2009 | 归入综述 |
| Bhuyan et al. 2010 | 方法继承 | Ardaneh et al. 2022 | Bessel 通道模拟对象 |
| Chichkov et al. 1996 | 理论基础 | Zhigilei et al. 2009 | 金属超快烧蚀 |
| Niziev & Nesterov 1999 | 理论基础 | 本综述 2026 | 全角谱 p 偏振透射 |
| Stoian et al. 2002 | 理论基础 | 本综述 2026 | 检验准静电阈值 |
| Gamaly et al. 2006 | 理论基础 | 本综述 2026 | 微爆通道假设 |
| Bhuyan et al. 2010 | 方法继承 | 本综述 2026 | 光针深度对照 |
| Li Z.-Z. et al. 2020 (O-FIB) | 竞争/对照 | Li, Allegre & Li 2022 | 竞争路线：远场诱导近场 |
| Li Z.-Z. et al. 2020 (O-FIB) | 方法继承 | 本综述 2026 | 对照反馈假设 |
| Gan et al. 2013 | 竞争/对照 | Li, Allegre & Li 2022 | 对照：STED 式 9 nm 光刻 |
| Bhardwaj et al. 2006 | 理论基础 | Ardaneh et al. 2022 | 纳米等离子体场增强 |
| Brunel 1987 | 理论基础 | Bhardwaj et al. 2006 | 界面场吸收 |
| Bhardwaj et al. 2006 | 竞争/对照 | Li, Allegre & Li 2022 | 竞争机制：等离子体局域化 |
| Niziev & Nesterov 1999 | 实验验证 | Meier et al. 2007 | 脉冲加工实验 |
| Meier et al. 2007 | 方法继承 | Hnatovsky et al. 2011 | 柱矢量脉冲加工 |
| Bhuyan et al. 2010 | 后续发展 | Rapp et al. 2016 | 玻璃→蓝宝石 |
| Gamaly et al. 2006 | 理论基础 | Rapp et al. 2016 | 受限微爆机理 |
| Rapp et al. 2016 | 方法继承 | Ardaneh et al. 2022 | Bessel 等离子体 |
| Rapp et al. 2016 | 竞争/对照 | Li, Allegre & Li 2022 | 对照：蓝宝石深通道 |
