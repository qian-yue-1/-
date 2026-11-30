# 05｜Gestalt 格式塔原则与信息图形设计

> 本专题研究视觉感知如何组织元素，以及如何将这些规律用于信息图形的信息分组、视觉编码、阅读路径和视觉层级。按确认方案建立 **10 项核心原则 + 2 项扩展研究概念**。此数量是本仓库的工作目录，不代表格式塔理论存在统一固定数量。

## 目录结构
```
05-Gestalt格式塔原则与信息图形设计/
├── README.md
├── 01-Gestalt格式塔理论总论.md
├── 02-核心视觉组织原则/
│   ├── 01-邻近原则-Law-of-Proximity.md
│   ├── 02-相似原则-Law-of-Similarity.md
│   ├── 03-图形背景原则-Figure-Ground.md
│   ├── 04-闭合原则-Law-of-Closure.md
│   ├── 05-连续性原则-Law-of-Continuity.md
│   ├── 06-对称与秩序原则-Symmetry-and-Order.md
│   ├── 07-简洁原则-Law-of-Pragnanz.md
│   ├── 08-共同命运原则-Common-Fate.md
│   ├── 09-共同区域原则-Common-Region.md
│   └── 10-统一连接原则-Uniform-Connectedness.md
├── 03-扩展研究概念/
│   ├── 01-同步原则-Law-of-Synchrony.md
│   └── 02-同构原则-Law-of-Isomorphism.md
├── 04-Gestalt设计案例库/README.md
└── 05-设计实践与经验总结/README.md
```

## 与现有目录的关系

| 目录 | 研究对象 | 核心问题 |
|---|---|---|
| 01-信息图形数据逻辑 | 五类数据组织逻辑 | 信息如何组织？ |
| 02-信息图形类型案例 | 表现类型与作品案例 | 信息如何呈现？ |
| 03-常用信息图形种类（如后续存在） | 常见图形种类 | 有哪些图形形式？ |
| 04-统计图形分析 | 统计方法与参考源码 | 统计图形如何计算和实现？ |
| 05-Gestalt专题 | 感知组织规律与设计实践 | 人如何组织视觉关系？ |

05 是跨目录设计方法体系，不是新的 01 数据逻辑类别，也不替代 02 案例类型。一个信息图案例可以同时使用多个 Gestalt 原则。

## 原则范围

### 10 项核心原则
1. 邻近（Proximity）
2. 相似（Similarity）
3. 图形—背景（Figure-Ground）
4. 闭合（Closure）
5. 连续性（Continuity / Good Continuation）
6. 对称与秩序（Symmetry and Order）
7. 简洁／良好形态（Prägnanz / Simplicity）
8. 共同命运（Common Fate）
9. 共同区域（Common Region）
10. 统一连接（Uniform Connectedness）

### 2 项扩展研究概念
11. 同步（Synchrony）
12. 同构（Isomorphism；按用户指定保留，理论地位不同于经典分组原则）

## 与用户 PDF 的对应关系

来源：《交互信息设计_编辑版.pdf》，第 33–44 页，章节 6.2「格式塔（Gestalt）学派与模式识别」。

| PDF 页码 | 教材标题 | 图示内容 |
|---|---|---|
| 34 | 邻近原则 | Before/After 点阵间距改变，形成两个群组 |
| 35 | 简单原则 | 繁复椅子与简化椅子图标 |
| 36 | 相似原则 | 形状、大小、颜色形成群组 |
| 37 | 闭合原则 | 不完整线索被识别为完整橄榄球形 |
| 38 | 对称原则 | 两个形状形成对称整体 |
| 39 | 连续性原则 | 平滑曲线被感知为连续路径 |
| 40 | 同步原则 | 文字实际描述同方向运动，术语更接近 Common Fate |
| 41 | 同域原则 | 标题并列 Common Fate / Region，图示标签为 Common Region |
| 42 | 同构原则 | 软盘图标的不同视觉变体 |
| 43–44 | 感知任务 | 10项基本感知任务、图表设计的感知任务等级；非 Gestalt 原则清单 |

**图示使用规则：** 本仓库记录图示摘要和页码，不复制教材中带有图库水印的图片。后续如需存放截图，须先确认版权许可。

## 术语校订
- Common Fate 与 Common Region 是不同原则：前者关注共同运动／变化，后者关注共同边界区域。PDF 第41页的图示为 Common Region，应拆开记录。
- Synchrony 强调变化时间一致；Common Fate 强调共同运动或变化模式相似。PDF 第40页文字描述“同方向运动”，与标题存在术语错位。本专题保留原页码并标注差异。
- Figure-Ground 是重要的知觉组织维度，PDF 第34–42页未单列，本专题补充。
- Uniform Connectedness 作为现代研究中的分组线索补充。
- Isomorphism 按用户确认方案作为扩展研究概念，不与经典分组原则等量齐观。

## 统一原则文档模板
每项原则记录：术语与定义、感知线索、视觉特征、信息图形应用、案例与来源、设计分析、实践流程、误用风险、适用边界、后续案例和参考文献。

## 参考资料
- 用户提供《交互信息设计_编辑版.pdf》，第33–44页。
- Wagemans et al. (2012), *A Century of Gestalt Psychology in Visual Perception: I. Perceptual Grouping and Figure-Ground Organization*, Psychological Bulletin, 138(6), 1172–1217. https://doi.org/10.1037/a0029333
- OpenStax, *Psychology 2e — Gestalt Principles of Perception*. https://openstax.org/books/psychology-2e/pages/5-6-gestalt-principles-of-perception
- MIT, *Perception* lecture. https://vis.csail.mit.edu/classes/6.859/lectures/05-Perception.pdf
- https://www.gestaltprinciples.com/

## 持续迭代规则
新增案例时记录可观察的视觉证据、原则如何影响分组／主体／路径、设计作用和误用风险；区分事实与推断；一个案例可关联多个原则；不要把设计经验夸大为普遍心理定律。