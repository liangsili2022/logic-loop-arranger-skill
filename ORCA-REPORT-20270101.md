# ORCA 审查报告 2027-01-01

仓库：`liangsili2022/logic-loop-arranger-skill`  
分支：`logic-loop-review-20270101`  
基线：`10e98eb`（与 `origin/main` 相同，工作树在开工时干净）  
作者（仅本仓库 local config）：`liangsili2022` / `197515422+liangsili2022@users.noreply.github.com`

## 审查结论

这是一个只做 Logic Pro 伴奏交接的 Codex skill，没有 DAW 写工程 API。可交付的问题在文档缺口和两个标准库脚本的输出契约，不在 Logic 真机自动化。

P0 没有。没有密钥、没有会破坏已有文件的默认行为、现有 10 个测试在修改前全部通过。

P1 修了 1 处：`create_delivery_notes.py` 对省略的 `--section` / `--stem` / `--note` 使用 `action="append", default=[]`。argparse 会把这个列表挂到 namespace 上；调用方如果改到这份空列表，下一次解析会带上残留。本机用一段解析复现了 `['LEAK']`。CLI 每次进程只解析一次，所以线上单次命令不受影响，但 `build_parser()` 可以被重复使用。现已改为 `default=None`，并加了回归测试。

P2 修了这些可交付项：

- 必填字段只含空白时仍会写出空行。现在拒绝并返回非 0，stderr 含 `must not be empty`。
- 字段内部换行会拆坏 brief 或 Markdown 列表。现在收成一行。
- `--out` 的父目录不存在时直接失败。现在会创建父目录。
- `.gitignore` 未忽略 `__pycache__/`、`*.pyc`，也未忽略 README 示例的默认输出 `producer-brief.txt` 和 `logic-delivery-notes.md`。

未改、留作下一步：

- producer brief 仍没有 SKILL 里提到的 structure target。硬加一行会改变所有现有输出，这次只锁住当前字段顺序。
- GitHub topics 和仓库 description 属于仓库设置，不放进这个 PR。
- 能量曲线和 stem 示例没有在 Logic Pro 里试听或导入。

## Issue 结果

开放 issue 只有 #10、#11、#12、#13、#14。全库 issue 另外还有已关闭的 #2、#3、#4。没有第 6 个开放 issue。

| Issue | 结果 |
| --- | --- |
| #10 提示词库 | 已补 `references/producer-prompt-library.md`。含 minimal intake、reference-comparison、revision、chorus-lift、sparse topline canvas。已从 README 和 SKILL.md 链接。不写歌词、主旋律或人声合成。 |
| #11 delivery note 模板 | 已补 `references/delivery-note-templates.md`。四种交接：songwriting demo、producer collaboration、sync-bed cue、stem-review。每段有可运行的 helper 命令，并写明不会从外部生成 chord track 或插件链。 |
| #12 stem package 示例 | 已补 `examples/stem-package-examples.md`。四种场景都有文件名、section map、source loop reference。Checklist 和 README 已链接。循环名标明是角色示例，不是 Apple Loop 商品名，也不是私有采样库。 |
| #13 Apple Loops 能量曲线 | 已补 `references/energy-curve-patterns.md`。五种曲线都有 section map 和 drums/bass/harmony/texture 角色。README 与 SKILL 已链接。未在 Logic Pro 中试听。 |
| #14 brief 格式化测试 | 已扩展 `tests/test_create_producer_brief.py` 和 `tests/test_create_delivery_notes.py`。覆盖字段顺序、缺省 References、重复 section/stem/note 的顺序（含重复项）、空白回退、sample rate / bit depth。仍只用标准库。格式契约写在 README 的 Formatting contract。 |

另外补了 `examples/example-briefs.md` 的 Example 8，对应路线图里“改已有伴奏而不是从零开始”。这不是第 6 个 issue。

## 修复清单

- `scripts/create_delivery_notes.py`：可变默认列表、空白字段、父目录、单行清洗。
- `scripts/create_producer_brief.py`：同样的空白字段、父目录、单行清洗；References 仅在清洗后仍有内容时出现，顺序固定在 Deliverable 之后。
- `.gitignore`：字节码和两个默认输出文件名。
- 新文档与链接：见上表。
- `CHANGELOG.md`、`ROADMAP.md`：未发布变更已记下；近期待办里只留下 GitHub topics / description。

## 测试结果

修改前：`python3 -m unittest discover -s tests`，10 tests，OK。

修改后：

```text
python3 -m compileall -q scripts tests
python3 -m unittest discover -s tests
Ran 24 tests in 0.551s
OK
```

新增覆盖包括 helper 的 CLI 输出、parser 重复使用，以及四份新文档的标题和 README/SKILL 链接。没有新依赖。

## 未验证

- 没有打开 Logic Pro，没有导入 stem，没有核对 Apple Loops 试听结果。文档里的小节时间和能量曲线是编曲建议，不是已听过的工程。
- 没有跑 GitHub Actions。CI 只在 pull request 和 `main` push 上触发；本分支推上去并开 PR 后才会在 `ubuntu-latest` 的 Python 3.11 和 3.12 上复跑。
- 没有改仓库 topics 或 description。

## 风险与对应测试

- 清洗字段会把故意换行收成空格。测试：`test_collapses_whitespace_inside_fields`。
- 只含空白的必填参数从“写出空行”变成失败。测试：两个 `test_rejects_blank_required_fields*`。
- `--out` 现在会创建父目录，错误路径也会把目录建出来。测试：`test_creates_parent_directory_for_output`。
- 新文档若被误读成 Logic 可被外部 API 编排，模板和 SKILL 都写了否定边界。测试只检查这些句子还在，不证明读者不会误读。

## 下一步

1. 等本 PR 的 CI。
2. 有 Logic Pro 会话时，用一份 delivery-note 模板做一次真实导入，只核对对齐、采样率和命名。
3. 若要 brief 与 SKILL 的 structure target 对齐，单独加可选 `--structure`，并把它放进字段顺序测试。
4. 仓库设置里补 topics 和 description，不和代码 PR 混在一起。
