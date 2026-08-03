# Awesome ChatGPT Prompts 


## 项目简介

这是 [Awesome ChatGPT Prompts](https://github.com/f/awesome-chatgpt-prompts) 的中文翻译版本。本项目致力于将由数百位贡献者提供的五千多条英文提示词翻译成中文，以帮助中文用户在使用 ChatGPT 和其他 AI 模型（如 Claude、Gemini、Hugging Face Chat、Llama、Mistral 等）时更加便利。

## 翻译说明

- **翻译内容**: 将原始英文提示词（act 名称和 prompt 内容）翻译成中文
- **翻译质量**: 使用自动化翻译工具结合人工审核，确保翻译准确自然
- **覆盖范围**: 涵盖各个领域专家的提示词，包括但不限于：
  - 编程开发（JavaScript、Python、Solidity 等）
  - 创意写作（诗人、小说家、编剧等）
  - 专业咨询（医生、律师、教师等）
  - 娱乐休闲（音乐家、魔术师、厨师等）
  - 商业管理（招聘官、市场营销、创业顾问等）

## 数据统计

- **总条目**: 5,000+ 条提示词
- **贡献者**: 200+ 位社区贡献者
- **语言**: 中文（基于英文原文翻译）
- **格式**: CSV 文件

## 文件结构

```
├── prompts.csv          # 原始英文提示词文件
├── prompts_zh.csv       # 中文翻译版本
├── translate_csv.py     # 翻译脚本
└── README.md           # 项目说明
```

## 使用方法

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

## 主要贡献者

> **完整贡献者列表**: 请查看[原始仓库](https://github.com/f/awesome-chatgpt-prompts)的贡献者页面

## 数据字段说明

| 字段名 | 中文说明 | 英文说明 |
|--------|----------|----------|
| 角色 | AI 角色名称 | act |
| 提示词 | 详细的提示词内容 | prompt |
| 面向开发者 | 是否面向开发者 | for_devs |
| 类型 | 内容类型 | type |
| 贡献者 | 贡献者信息 | contributor |

## 相关资源

- 🌐 **[原始英文版本](https://github.com/f/awesome-chatgpt-prompts)** - Awesome ChatGPT Prompts 官方仓库
- 🌐 **[在线查看器](https://prompts.chat)** - 原始项目的在线提示词查看器
- 📊 **[Hugging Face 数据集](https://huggingface.co/datasets/fka/awesome-chatgpt-prompts)** - 原始数据的 Hugging Face 数据集

