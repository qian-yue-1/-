# 03｜风格克隆与迁移提示词

## 1. 四种工作模式

### extract｜提取风格
1. 确认实际风格参考；
2. 按 13 系统逐项观察，区分事实与推断；
3. 提取核心风格基因，排除非核心题材元素；
4. 给规则记录来源、状态、边界、依赖、冲突和检查办法；
5. 建立 style_profile，不混入单次项目主题；
6. 输出记忆胶囊和版本号。

### apply｜迁移到新主题
1. 解析对象、受众、动作、环境、文案、画幅和交付；
2. 调用有效 style_profile 规则；
3. 为新对象重新分配关系角色，不照搬旧物料；
4. 检查主体变化对尺度、密度、锚点、光线和版式的影响；
5. 生成任务 JSON 和四版本提示词；
6. 生成后验收，不通过则进入 revise。

### revise｜有边界修订
1. 指定有效基线图和任务版本；
2. 写出可见偏差，不使用“再高级一点”；
3. 判断问题属于参考误读、内容关系、规则冲突、模型执行或交付错误；
4. 冻结所有非目标必须项；
5. 修改一个变量或最小关联集合；
6. 检查目标改善与非目标受损，保存修订记录。

### audit｜审核
分别检查风格保持、内容符合、锁定保持、图文结构、技术交付、系列一致性。状态可用 pass / fail / unknown / not_applicable / not_generated / unreviewed。

## 2. 主题迁移主指令（可直接复制）

```text
启动风格克隆系统，模式：apply。
调用已确认的风格档案：{profile_id}@{version}。
本次主题：{theme}；受众：{audience}；用途：{purpose}。
交付数量：{count}；画幅：{aspect_ratio}；文字策略：{text_policy}。

当前内容：
- 主体：{subject}
- 动作/状态：{action}
- 环境：{environment}
- 必须呈现的事实与文字：{required_facts_and_text}
- 主体与环境关系：{subject_environment_relation}

叙事意图：{narrative_intent}
入口点：{entry_point}
视觉路径：{visual_path}
停留点：{destination}
主要张力：{primary_tension}

必须保留的风格规则：{must_preserve_rule_ids}
项目锁定项：{project_locked}
允许改变：{allowed_changes}
真实风险/排除项：{negative_constraints}

先检查风格档案是否可访问、版本是否匹配。若不可访问，不得凭记忆虚构。
保留核心风格关系，但为新主题重新设计承担关系的主体、器物和环境。
复核主体数量、尺度、密度、锚点、色光、图文比例和阅读路径。
输出中文 JSON、英文 JSON、中文简易提示词、自然语言提示词。
四种输出必须语义一致；先给任务设计与提示词，不要自行出图。
```

## 3. revise 定向修订指令

```text
启动 revise。有效基线：{output_ref}；对应任务/风格版本：{task_ref/profile_ref}。
可见偏差：{observable_deviation}。目标变化：{target_change}。
必须保护：{protected_items}。涉及规则：{rule_ids}。
先诊断偏差来源：参考误读 / 内容关系 / 规则冲突 / 模型未执行 / 局部表现 / 技术交付。
仅修改一个变量或最小关联集合，不重写无关风格描述。
列出修改前后差异、预期效果、可能副作用和复验标准。
```

## 4. audit 审核指令

```text
启动 audit。请根据当前任务、style_profile、实际提交的 Prompt 和生成结果进行审核。
六个维度分别给出 pass / fail / unknown / not_applicable / not_generated / unreviewed，
每项必须附可见证据，不得以主观总分掩盖单项 must 失败。
检查风格、内容、锁定项、图文结构、技术交付和系列一致性。
指出偏差位置、涉及规则、建议修订范围；不要直接覆盖原档案。
```

## 5. 编译原则

- 精确词优先：描述可见变量，不用抽象赞美词代替设计。
- 结构优先：说明元素之间的关系，而非堆叠风格名。
- 意图与变量双轨：先说明叙事意图，再写视觉变量。
- 正向优先：先说明应出现什么；负向限制只针对已知风险。
- 四版本一致：主题、数量、颜色、画幅、主体关系、文字策略和锁定项不能冲突。
- JSON 通常是给人或 LLM 的中间任务设计表，不应假设图像后端把它当作原生 API。

## 6. 自然语言 Prompt 骨架

```text
为【受众/用途】创作一张【画幅】的【图像类型】。

内容：表现【主体】处于【动作/状态】，与【环境】形成【主体—环境关系】；
希望观众先注意到【入口点】，随后沿【视觉路径】读到【停留点】，感到【叙事意图】。

风格：保留【核心风格关系一】、【核心风格关系二】；
构图与尺度：【主体位置】、【前中后景/遮挡】、【留白】、【相对尺度】；
色彩：【主色及区域】、【辅色】、【强调色及承担对象】；
光线：【方向】、【软硬】、【光比】、【叙事作用】；
表现：【线质/笔触/形体概括】、【边缘层级】、【完成度/密度分配】、【材质纹理来源】。

必须保持：【项目锁定项】。
允许改变：【可变项】。
避免：【与本任务有关的排除项】。
准确中文正文建议后期排版添加。
```

## 7. 负向约束写法

避免抽象否定，明确对象和风险：
- 不推荐：no bad quality；推荐：no unrelated decorative text in the background。
- 不推荐：no ugly；推荐：avoid hard black outlines around distant objects。
- 不推荐：no AI look；推荐：avoid uniform micro-detail across sky, ground, and subject。
- 不推荐：no cartoon；推荐：do not alter the product's required structural proportions。

MUST、LOCKED 等只是工作标记，不代表后端真实具备权重、掩模或硬约束能力。