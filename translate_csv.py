#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CSV文件翻译脚本
将prompts.csv中的英文内容翻译成中文
支持断点续传功能和批量翻译
"""

import csv
import sys
import os
from googletrans import Translator
import time

def translate_text(text, translator, max_retries=3):
    """翻译文本，带重试机制"""
    if not text or text.strip() == '':
        return text

    # 如果文本太长，截断处理
    if len(text) > 5000:
        text = text[:5000]

    for attempt in range(max_retries):
        try:
            result = translator.translate(text, src='en', dest='zh-cn')
            return result.text
        except Exception as e:
            if attempt < max_retries - 1:
                wait_time = min(2 ** attempt, 10)  # 最多等待10秒
                time.sleep(wait_time)
                continue
            else:
                print(f"翻译失败，保留原文: {str(e)[:50]}")
                return text  # 失败时返回原文

def translate_batch(texts, translator, batch_size=10):
    """批量翻译文本"""
    results = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]
        batch_results = []
        for text in batch:
            translated = translate_text(text, translator)
            batch_results.append(translated)
            time.sleep(0.1)  # 避免请求过快
        results.extend(batch_results)

        if i % 50 == 0 and i > 0:
            print(f"已批量翻译 {i + len(batch)} 个文本...")

    return results

def load_progress(output_file):
    """加载已翻译的进度"""
    if not os.path.exists(output_file):
        return 0, []

    try:
        with open(output_file, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            translated_rows = list(reader)
        return len(translated_rows), translated_rows
    except:
        return 0, []

def save_progress(output_file, translated_rows):
    """保存翻译进度"""
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(translated_rows)

def translate_csv(input_file, output_file):
    """翻译CSV文件，支持断点续传"""
    translator = Translator()

    # 读取原始CSV文件
    print("正在读取CSV文件...")
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)
        total_rows = len(rows)

    print(f"共找到 {total_rows} 行数据")

    # 检查已有进度
    completed_rows, translated_rows = load_progress(output_file)
    start_idx = completed_rows if completed_rows > 0 else 0

    if start_idx > 0:
        print(f"检测到已翻译进度，从第 {start_idx + 1} 行继续...")
    else:
        # 添加表头
        translated_row = [
            '角色',
            '提示词',
            '面向开发者',
            '类型',
            '贡献者'
        ]
        translated_rows.append(translated_row)
        start_idx = 1

    # 收集需要翻译的数据
    acts_to_translate = []
    prompts_to_translate = []
    row_indices = []

    for idx in range(start_idx, total_rows):
        row = rows[idx]

        if len(row) < 5:
            # 数据不完整，直接添加
            translated_row = row
            translated_rows.append(translated_row)
            continue

        acts_to_translate.append(row[0])
        prompts_to_translate.append(row[1])
        row_indices.append(idx)

    # 批量翻译
    print(f"开始批量翻译 {len(acts_to_translate)} 个角色和提示词...")
    translated_acts = translate_batch(acts_to_translate, translator)
    translated_prompts = translate_batch(prompts_to_translate, translator)

    # 重组翻译后的行
    for i, idx in enumerate(row_indices):
        row = rows[idx]
        translated_row = [
            translated_acts[i],
            translated_prompts[i],
            row[2],  # for_devs
            row[3],  # type
            row[4]   # contributor
        ]
        translated_rows.append(translated_row)

        # 每处理100行显示一次进度
        if (i + 1) % 100 == 0:
            progress = ((start_idx + i + 1) / total_rows) * 100
            print(f"已重组 {start_idx + i + 1}/{total_rows} 行 ({progress:.1f}%)...")

    # 最终保存
    save_progress(output_file, translated_rows)
    print(f"翻译完成！已保存到 {output_file}")

if __name__ == '__main__':
    input_file = 'prompts.csv'
    output_file = 'prompts_zh.csv'

    try:
        translate_csv(input_file, output_file)
    except KeyboardInterrupt:
        print("\n翻译已中断，已保存当前进度")
        sys.exit(1)
    except Exception as e:
        print(f"发生错误: {e}")
        sys.exit(1)

