---
name: implement-code
description: Implement and verify scoped code changes, bug fixes, repository configuration, and research scripts. Use for concrete implementation requests or approved designs; route unresolved product decisions to brainstorming.
---

# 实现与验证

明确任务直接执行。新产品方向不明时才用 `brainstorming`；研究脚本与配置维护不需要完整产品设计。复杂路径判断见 [选路矩阵](references/build-path-matrix.md)。

## 定位与完成条件

1. 查看相关工作树状态、局部约束、现有实现与项目测试命令，保留用户改动。
2. Bugfix 先复现或取得足够的错误证据，区分根因与猜测；不能复现则说明已知范围。
3. 给出匹配任务的完成条件和简短计划。已有 design/spec/tasks 就复用；只有跨会话状态确实需要时才用 `planning-with-files`。

## 实现

- 优先现有模式和依赖；新增依赖要说明解决的问题。第三方 API 根据实际版本核对官方文档，Context7 可用时使用，不以单一 MCP 缺失为停工理由。
- 改动限制在目标行为及必要调用处；处理边界、错误与兼容性，不顺手重构无关模块。
- 独立调研或验证适合子代理时可分派明确范围；同文件修改顺序执行。主代理负责集成与结论。
- 英文标识符与代码注释，中文用户文档；凭据留在被忽略的配置中。

## 验证闭环

按改动选择最小且充分的验证：

| 改动 | 证据 |
| --- | --- |
| 文档 / rules / skills | 语法、路径、同步与有代表性的任务走查 |
| Bugfix / 状态逻辑 | 失败条件和成功条件；有价值时补能防回归的测试 |
| API / 数据 / 持久化 | 相关单元或集成测试，含边界与兼容性 |
| UI | 关键用户操作、相关错误/空态与必要视口；测试或可用浏览器实际验证 |
| 研究脚本 | 小样本运行、输入/输出和可复现命令；区分模拟数据与真实数据 |

检查失败时定位原因并修复；每次重试应有新假设。遇到权限、缺凭据或环境问题，完成独立部分后报告未验范围，不无限重跑同一命令。约定检查通过后，除非发现新风险，不重复全量测试。

## 交付

自查 diff，报告行为变化、实际运行的验证及限制；不把「应该通过」写成已测。不自动 commit/push。

有实质项目进展时按 `session-wrap` 更新相关状态；单纯配置维护走仓库维护收尾，不改变业务主线。
