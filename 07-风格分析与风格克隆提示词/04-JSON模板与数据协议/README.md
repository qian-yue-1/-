# 04｜JSON 模板与数据协议

## 1. 三类核心记录

完整系统使用三类相互关联的记录：
1. style_profile：长期风格档案；
2. image_task：本次主题任务；
3. image_review：本次输出验收记录。

生成 Prompt 是从“风格档案 + 当前任务”编译出的执行文本，不取代完整档案。

## 2. style_profile 模板

```json
{
  "profile_id": "SC-INFOGRAPHIC-001",
  "version": "1.0.0",
  "name": "风格名称",
  "reference_scope": [
    {"reference_id": "style-ref-01", "role": "style_reference", "source": "文件名或链接", "scope_note": "作品级风格参考"}
  ],
  "style_identity": {
    "status": "active",
    "narrative_stance": {"value": "画面如何组织叙事和观看", "fact_type": "inference", "evidence": ["style-ref-01"]},
    "core_style_gene": ["可复用关系规则1", "可复用关系规则2"],
    "non_core_elements": ["可替换的旧题材元素"],
    "boundaries": ["不适用范围或不相容画法"]
  },
  "systems": {
    "A1_style_identity": {"status": "active", "observations": [], "rules": []},
    "B1_color": {"status": "active", "observations": [], "rules": []},
    "B2_lighting": {"status": "active", "observations": [], "rules": []},
    "B3_composition": {"status": "active", "observations": [], "rules": []},
    "B4_scale": {"status": "pending", "observations": [], "rules": []},
    "C1_painting_language": {"status": "active", "observations": [], "rules": []},
    "C2_edge_hierarchy": {"status": "pending", "observations": [], "rules": []},
    "C3_finish_control": {"status": "pending", "observations": [], "rules": []},
    "C4_material_texture": {"status": "active", "observations": [], "rules": []},
    "D1_subject_design": {"status": "inactive", "observations": [], "rules": []},
    "E1_information_density": {"status": "active", "observations": [], "rules": []},
    "E2_visual_anchor": {"status": "active", "observations": [], "rules": []},
    "E3_visual_tension": {"status": "active", "observations": [], "rules": []}
  },
  "rules": [
    {
      "rule_id": "B3-001",
      "system": "B3_composition",
      "requirement_type": "style",
      "change_attribute": "core",
      "execution_level": "must",
      "condition": "适用条件",
      "rule": "可检查的关系描述",
      "source": ["style-ref-01"],
      "requires": [],
      "excludes": [],
      "check": "验收方法"
    }
  ]
}
```

系统状态允许值：active / inactive / not_applicable / pending。规则属性建议区分 core / conditional / locked / free；执行级别 must / should / may。

## 3. image_task 模板

```json
{
  "task_id": "task-001",
  "profile_ref": "SC-INFOGRAPHIC-001@1.0.0",
  "mode": "apply",
  "theme": "本次主题",
  "audience": "目标受众",
  "deliverable": {"count": 1, "aspect_ratio": "3:4", "text_policy": "先生成底图，准确文字后期排版"},
  "content": {"subject": "核心对象", "required_facts": [], "environment": "场景", "action_or_state": "动作/状态", "required_text": []},
  "narrative": {"intent": "受众应理解或感受到什么", "subject_environment_relation": "主体与环境关系", "visual_path": "入口→路径→停留点", "tension": "关键对照"},
  "adaptation": {"must_preserve_rule_ids": [], "project_locked": [], "allowed_changes": [], "design_choices": []},
  "backend": {"name": "实际模型", "version": null, "reference_inputs": [], "capabilities_unknown": []}
}
```

## 4. image_review 模板

```json
{
  "review_id": "review-001",
  "task_ref": "task-001",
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
  "next_action": "记录偏差与修订范围"
}
```

## 5. 四版本提示词输出

四版本必须来自同一个 style_profile + image_task，以下字段保持一致：主题、主体数量、主体关系、画幅、主色/强调色、主要构图、文字策略、必须保留项、排除项。

### A 中文 JSON
```json
{"任务":"为【受众】制作【主题】信息图","风格档案":"{profile_id}@{version}","主体":"【主体】","构图":"【主锚点、路径、留白】","色彩":"【主色、辅色、强调色及分配】","光线与表现":"【光线、线质、边缘、材质】","必须保留":["【规则/内容】"],"允许改变":["【可变项】"],"排除":["【真实风险】"],"交付":"【数量、比例、文字策略】"}
```

### B 英文 JSON
```json
{"task":"Create a 【theme】 infographic for 【audience】","style_profile":"{profile_id}@{version}","subject":"【subject】","composition":"【anchor, visual path, negative space】","color_system":"【dominant, secondary, accent colors and distribution】","lighting_and_rendering":"【lighting, line quality, edges, material】","must_preserve":["【rules/content】"],"allowed_changes":["【variables】"],"negative_constraints":["【actual risks】"],"delivery":"【count, aspect ratio, text policy】"}
```

### C 中文简易 Prompt
```text
制作一张【画幅】的【主题】信息图海报：以【主体】为视觉中心，采用【核心构图关系】组织【流程/知识节点】；使用【色彩关系】和【光线/绘画语言】；四周配置【信息模块】并以【连接方式】形成阅读路径。整体保持【核心风格基因】，必须保留【锁定项】，允许改变【可变项】。避免【排除项】。准确中文正文后期排版添加。
```

### D 自然语言 Prompt（英文骨架）
```text
Create a 【aspect ratio】 visual infographic for 【audience】 about 【theme】.
Make 【subject】 the primary visual anchor. Organize 【modules】 through 【composition and connection logic】, guiding the viewer from 【entry point】 to 【destination】.
Preserve 【core style genes】. Use 【color distribution】, 【lighting logic】, and 【rendering language】. Keep 【locked items】 unchanged; adapt 【allowed variables】. Avoid 【negative constraints】. Typeset final Chinese copy separately.
```

## 6. 后端能力记录

记录真实后端名称、版本、参考输入、尺寸、种子、实际提交文本和已验证能力。未知能力写 null / unknown。不要假设 JSON 是模型原生 API，也不要假设不同模型的种子、权重或参考图控制能力等价。