<div align="center"><img src="https://raw.githubusercontent.com/alanchan-io/Axima/main/assets/axima-logo.png" width="100" alt="Axima"></div>

# axima-agent-map · 代码理解层

让 Agent 看懂代码结构与依赖关系。

## 这是什么 / What is it

**中文**：让 Agent 看懂代码结构与依赖关系。 这是 Axima 系列中的技术模块，可单独使用，也可与其他 Axima 模块组合。

**English**: Import `RepoMap` / `ast_index` to parse a repo. This is a technology module in the Axima series. It can be used standalone or composed with other Axima modules.

## 快速开始 / Quick start

在仓库根目录用 Python 3.12 运行。示例只用标准库，无需安装依赖、配置密钥或运行本地模型。

From the repository root, run the example with Python 3.12. It uses only the
standard library and needs no API keys or local model.

```sh
python examples/quickstart.py
```

```text
Symbols: ['square', 'area']
Callers of square: ['area']
Callees of area: ['square']
```

[示例](examples/quickstart.py) 在临时目录中创建一个 Python 文件。
`ASTIndex.index_file()` 只解析代码，不执行它。`area` 调用 `square`，
所以从两个方向查询都能看到这条调用关系。

The [example](examples/quickstart.py) creates a temporary Python file.
`ASTIndex.index_file()` parses it without executing it. Since `area` calls
`square`, `get_callers("square")` and `get_callees("area")` show the same
call in opposite directions.

可以把这些名称作为代码上下文传给其他 Axima 模块。示例本身不连接任何服务。

You can pass these names to other Axima modules as code context. The example
does not connect to any service.

## 接入 MCP / MCP integration

**中文**：Use as MCP tool for code context.

**English**: Use as MCP tool for code context.

## 与其他 Axima 技术的关系 / Relation

本模块属于 Axima Agent 技术栈。系列总览见 https://github.com/alanchan-io/Axima
Part of the Axima Agent stack. Overview: https://github.com/alanchan-io/Axima

## License

见仓库 LICENSE / See repo LICENSE.
