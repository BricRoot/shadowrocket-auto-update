# Shadowrocket lazy.conf 自动更新

每天自动获取上游最新的 `lazy.conf`，并把自定义策略组和规则插入对应区块开头。

## 仓库结构

```text
.
├── .github/workflows/update.yml
├── proxygroup.txt
├── rule.txt
├── update.py
└── lazy.conf
```

## 使用方法

1. 将本仓库文件上传到自己的 GitHub 仓库。
2. 进入 `Settings → Actions → General → Workflow permissions`。
3. 选择 **Read and write permissions** 并保存。
4. 在 `rule.txt` 中填写自定义规则，每行一条。
5. 在 `proxygroup.txt` 中填写自定义策略组，每行一条。
6. 进入 `Actions → Update Shadowrocket Rules → Run workflow`，手动运行一次。

之后会每天北京时间 08:00 自动更新。修改 `rule.txt`、`proxygroup.txt` 或 `update.py` 也会触发更新。

## 说明

- 每次都从上游重新下载原始配置，不会在旧的生成文件上反复追加，因此不会因每日运行而重复累积自定义内容。
- 自定义策略组插入 `[Proxy Group]` 标题后的第一行。
- 自定义规则插入 `[Rule]` 标题后的第一行，因此会优先于上游规则匹配。
- `lazy.conf` 是生成结果，不建议直接编辑。
- 请确保策略组引用的节点名称、策略组名称与上游配置中的实际名称一致。
- 若上游配置缺少或重复出现目标区块，脚本会报错并停止，不会提交不完整结果。
