# Awesome ChatGPT Prompts - 中文版

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0%201.0-lightgrey.svg)](http://creativecommons.org/publicdomain/zero/1.0/)

> **分享、发现和收集来自社区的提示词。免费且开源——为您的组织自托管以实现完全隐私。**

## 📖 项目简介

这是 [Awesome ChatGPT Prompts](https://github.com/f/awesome-chatgpt-prompts) 的中文翻译版本。本项目致力于将由数百位贡献者提供的五千多条英文提示词翻译成中文，以帮助中文用户在使用 ChatGPT 和其他 AI 模型（如 Claude、Gemini、Hugging Face Chat、Llama、Mistral 等）时更加便利。

## 🤖 翻译说明

- **翻译内容**: 将原始英文提示词（act 名称和 prompt 内容）翻译成中文
- **翻译质量**: 使用自动化翻译工具结合人工审核，确保翻译准确自然
- **覆盖范围**: 涵盖各个领域专家的提示词，包括但不限于：
  - 编程开发（JavaScript、Python、Solidity 等）
  - 创意写作（诗人、小说家、编剧等）
  - 专业咨询（医生、律师、教师等）
  - 娱乐休闲（音乐家、魔术师、厨师等）
  - 商业管理（招聘官、市场营销、创业顾问等）

## 📊 数据统计

- **总条目**: 5,000+ 条提示词
- **贡献者**: 200+ 位社区贡献者
- **语言**: 中文（基于英文原文翻译）
- **格式**: CSV 文件

## 📁 文件结构

```
├── prompts.csv          # 原始英文提示词文件
├── prompts_zh.csv       # 中文翻译版本
├── translate_csv.py     # 翻译脚本
└── README.md           # 项目说明
```

## 🚀 使用方法

### 直接使用

1. 下载 `prompts_zh.csv` 文件
2. 在 Excel、Google Sheets 或其他 CSV 查看器中打开
3. 根据您的需求选择合适的中文提示词
4. 复制提示词到 ChatGPT 或其他 AI 模型中使用

### 程序化使用

```python
import csv

# 读取中文提示词
with open('prompts_zh.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)  # 跳过表头
    for row in reader:
        act, prompt, for_devs, type_, contributor = row
        print(f"角色: {act}")
        print(f"提示词: {prompt}")
        print("---")
```

## 🙏 主要贡献者

以下是原始英文版本的部分贡献者（按字母顺序排列）：

- **@aiTrainee** - AI 训练专家
- **@devisasari** - 创意写作和营销专家
- **@ersinyilmaz** - 技术作家
- **@f** - 项目发起人
- **@giorgiop** - 开发者
- **@iamcanturk** - 开发者
- **@iuzn** - 开发者
- **@JonathanDn** - 开发者
- **@Mythli** - 开发者
- **@rajudandigam** - 开发者
- **@semihkislar** - 开发者
- **@sinanerdinc** - 开发者
- **@sinansonmez** - 开发者
- **@wkaandemir** - 开发者

> **完整贡献者列表**: 请查看[原始仓库](https://github.com/f/awesome-chatgpt-prompts)的贡献者页面

## 📋 数据字段说明

| 字段名 | 中文说明 | 英文说明 |
|--------|----------|----------|
| 角色 | AI 角色名称 | act |
| 提示词 | 详细的提示词内容 | prompt |
| 面向开发者 | 是否面向开发者 | for_devs |
| 类型 | 内容类型 | type |
| 贡献者 | 贡献者信息 | contributor |

## 🔗 相关资源

- 🌐 **[原始英文版本](https://github.com/f/awesome-chatgpt-prompts)** - Awesome ChatGPT Prompts 官方仓库
- 🌐 **[在线查看器](https://prompts.chat)** - 原始项目的在线提示词查看器
- 📊 **[Hugging Face 数据集](https://huggingface.co/datasets/fka/awesome-chatgpt-prompts)** - 原始数据的 Hugging Face 数据集

## 📚 学习资源

如果您想学习如何编写有效的 AI 提示词，推荐以下资源：

- **"The Art of ChatGPT Prompting"** - 编写清晰有效提示词的指南
- **"How to Make Money with ChatGPT"** - 使用 ChatGPT 赚钱的策略和技巧
- **"The Art of Midjourney AI"** - 学习为 Midjourney AI 编写图像提示词

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进翻译质量！

### 翻译贡献指南

1. 检查翻译准确性
2. 确保中文表达自然流畅
3. 保持原始含义不变
4. 提交 PR 时请说明修改内容

## 📄 许可证

本项目采用 [CC0 1.0 Universal](http://creativecommons.org/publicdomain/zero/1.0/) 许可证。

您可以自由复制、修改、分发和使用这些提示词——即使用于商业目的——无需请求许可或注明出处。所有贡献到本仓库的提示词都发布到公共领域。

## ⚠️ 注意事项

- 有时某些提示词可能不会按预期工作或被 AI 拒绝
- 请尝试重新提问、开启新对话，或重新登录
- 如果这些方法都不奏效，请尝试用自己的话重写提示词，同时保持指令相同

## 📞 联系方式

如果您有任何问题或建议，请：

1. 提交 [GitHub Issue](https://github.com/your-username/awesome-chatgpt-prompts-zh/issues)
2. 发送邮件至您的邮箱

---

**⭐ 如果这个项目对您有帮助，请给它一个星标！**
