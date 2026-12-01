# 04｜结构化数据与四版本 Prompt 模板

## 1. 三类核心记录

SC-IMG 使用三个分层记录，不能将它们压缩成一段 Prompt：

- `style_profile`：风格身份、参考来源、13 系统状态、规则、边界和版本。
- `image_task`：当前主题、受众、内容、叙事、交付、项目锁定和允许变化。
- `image_review`：生成结果、验收证据、偏差和下一步动作。

## 2. style_profile 最小模板

```json
{
  "profile_id": "STYLE-001",
  "version": "1.0.0",
  "name": "风格名称",
  "reference_scope": [
    {
      "reference_id": "style-ref-01",
      "role": "style_reference",
      "source": "实际文件名或链接",
      "scope_note": "作品级风格参考"
    }
  ],
  "style_identity": {
    "status": "active",
    "narrative_stance": {
      "value": "画面如何组织叙事和观看",
      "fact_type": "inference",
      "evidence": ["style-ref-01"]
    },
    "core_style_gene": ["可复用的特征—关系规则"],
    "non_core_elements": ["可被替换的旧题材元素"],
    "boundaries": ["不适用范围或不相容画法"]
  },
  "systems": {
    "A1_style_identity": {"status": "pending", "observations": [], "rules": []},
    "B1_color": {"status": "pending", "observations": [], "rules": []},
    "B2_lighting": {"status": "pending", "observations": [], "rules": []},
    "B3_composition": {"status": "pending", "observations": [], "rules": []},
    "B4_scale": {"status": "pending", "observations": [], "rules": []},
    "C1_painting_language": {"status": "pending", "observations": [], "rules": []},
    "C2_edge_hierarchy": {"status": "pending", "observations": [], "rules": []},
    "C3_finish_control": {"status": "pending", "observations": [], "rules": []},
    "C4_material_texture": {"status": "pending", "observations": [], "rules": []},
    "D1_subject_design": {"status": "pending", "observations": [], "rules": []},
    "E1_information_density": {"status": "pending", "observations": [], "rules": []},
    "E2_visual_anchor": {"status": "pending", "observations": [], "rules": []},
    "E3_visual_tension": {"status": "pending", "observations": [], "rules": []}
  },
  "rules": []
}
```

## 3. 单条规则结构

```json
{
  "rule_id": "B3-001",
  "system": "B3_composition",
  "requirement_type": "style",
  "change_attribute": "core",
  "execution_level": "must",
  "condition": "规则成立的任务条件",
  "subject": "规则作用对象",
  "rule": "具体的视觉特征与关系",
  "requires": [],
  "excludes": [],
  "source": ["style-ref-01"],
  "check": "如何观察和验收"
}
```

建议将规则类别区分为风格核心、项目锁定、条件性规则、自由变量；执行级别与变化属性应分开记录。不要把条件性参数提升为通用默认。

## 4. image_task 模板

```json
{
  "task_id": "image-task-001",
  "profile_ref": "STYLE-001@1.0.0",
  "mode": "apply",
  "theme": "本次主题",
  "audience": "目标受众",
  "deliverable": {
    "count": 1,
    "aspect_ratio": "3:4",
    "text_policy": "生成视觉底图，准确中文后期排版"
  },
  "content": {
    "subject": "核心对象",
    "required_facts": [],
    "environment": "场景",
    "action_or_state": "动作或状态",
    "required_text": []
  },
  "narrative": {
    "intent": "受众应理解或感受到什么",
    "subject_environment_relation": "主体与环境关系",
    "visual_path": "入口→路径→停留点",
    "tension": "关键对照"
  },
  "adaptation": {
    "must_preserve_rule_ids": [],
    "project_locked": [],
    "allowed_changes": [],
    "design_choices": []
  },
  "backend": {
    "name": "实际模型名称",
    "version": null,
    "reference_inputs": [],
    "capabilities_unknown": []
  }
}
```

## 5. 四版本提示词编译

四个版本必须来自同一份 `style_profile + image_task`，在主题、主体数量、主体关系、画幅、主色/强调色、主要构图、文字策略、必须保留项和排除项上保持语义一致。

### A. 中文 JSON

```json
{
  "任务": "为【受众】制作【主题】信息图",
  "风格档案": "STYLE-001@1.0.0",
  "主体": "【主体】",
  "构图": "【主锚点、路径、留白】",
  "色彩": "【主色、辅色、强调色及区域分配】",
  "光线与表现": "【光线、线质、边缘、材质】",
  "必须保留": ["【规则或内容】"],
  "允许改变": ["【可变项】"],
  "排除": ["【真实风险】"],
  "交付": "【数量、比例、文字策略】"
}
```

### B. English JSON

```json
{
  "task": "Create a 【theme】 infographic for 【audience】",
  "style_profile": "STYLE-001@1.0.0",
  "subject": "【subject】",
  "composition": "【anchor, visual path, negative space】",
  "color_system": "【dominant, secondary, accent colors and distribution】",
  "lighting_and_rendering": "【lighting, line quality, edges, material】",
  "must_preserve": ["【rules or content】"],
  "allowed_changes": ["【variables】"],
  "negative_constraints": ["【actual risks】"],
  "delivery": "【count, aspect ratio, text policy】"
}
```

### C. 中文简易提示词

```text
制作一张【画幅】的【主题】信息图海报：以【主体】为视觉中心，采用【核心构图关系】组织【流程/知识节点】；使用【色彩关系】和【光线/绘画语言】；配置【信息模块】并以【连接方式】形成阅读路径。整体保持【核心风格基因】，必须保留【锁定项】，允许改变【可变项】。避免【排除项】。准确中文正文后期排版添加。
```

### D. 自然语言提示词（默认英文）

```text
Create a 【aspect ratio】 visual infographic for 【audience】 about 【theme】.

Make 【subject】 the primary visual anchor. Organize 【process or knowledge modules】 through 【composition and connection logic】, guiding the viewer from 【entry point】 to 【destination】.

Preserve these style relationships: 【core style genes】. Use 【color distribution】, 【lighting logic】, and 【rendering language】. Keep 【locked items】 unchanged; adapt 【allowed variables】 to the new theme. Avoid 【specific negative constraints】.

Generate the visual layout without relying on long, exact Chinese text; typeset final Chinese copy separately.
```

## 6. 编译顺序与禁则

自然语言编译顺序：任务与交付 → 核心风格关系 → 主体/动作/环境 → 空间与尺度 → 色彩/光线/绘画语言 → 密度/边缘/完成度/锚点 → 准确文字 → 真实风险排除项。

禁则：
- 不以抽象形容词替代视觉变量。
- 不将 JSON 的 must/locked 当成模型真实权重或硬约束。
- 不要求图像模型直接生成大段绝对准确的中文正文。
- 不把旧主题物料直接移植到新主题。
- 不因失败无限加长 Prompt；先定位具体规则、关系或后端能力问题。
- 不得让中英文版本在数量、色彩、主体关系和交付要求上互相冲突。

## 7. image_review 模板

```json
{
  "review_id": "review-001",
  "task_ref": "image-task-001",
  "output_ref": "实际输出文件或链接",
  "status": "candidate",
  "checks": {
    "style_fidelity": {"status": "unreviewed", "evidence": ""},
    "content_accuracy": {"status": "unreviewed", "evidence": ""},
    "locked_items": {"status": "unreviewed", "evidence": ""},
    "information_structure": {"status": "unreviewed", "evidence": ""},
    "technical_delivery": {"status": "unreviewed", "evidence": ""},
    "series_consistency": {"status": "not_applicable", "evidence": ""}
  },
  "next_action": "生成后填写偏差与修订范围"
}
```

## 8. 后端能力记录

记录实际模型名称、版本、输入参考、画幅、种子（如适用）、真实提交的 Prompt、已验证能力和未知能力。不要推断后端支持 JSON、参考图权重、种子复现或硬约束；未经实测一律标为 unknown。
