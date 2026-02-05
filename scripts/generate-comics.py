#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
仅生成蔡志忠风格漫画配图
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_article_images import generate_image


def main():
    if len(sys.argv) < 4:
        print("用法: python generate-comics.py <文章标题> <文章文件> <输出目录>")
        sys.exit(1)

    article_title = sys.argv[1]
    article_file = sys.argv[2]
    output_dir = sys.argv[3]

    # 读取文章内容
    with open(article_file, 'r', encoding='utf-8') as f:
        article_content = f.read()

    print(f"\n处理文章: {article_title}")

    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    # 生成3张蔡志忠风格漫画
    print("\n[生成蔡志忠风格漫画]")

    # 漫画1：关键场景
    comic1_prompt = """蔡志忠漫画风格，中国古代漫画。历史文章的关键戏剧场景。简约白描线条，水墨晕染，夸张幽默的人物表情。古代服饰，生动有趣的漫画构图。"""

    output1 = os.path.join(output_dir, f"{article_title}-01-关键场景.jpg")
    result1 = generate_image(comic1_prompt, output1)
    if not result1:
        sys.exit(1)

    # 漫画2：人物对话
    comic2_prompt = """蔡志忠漫画风格，中国古代漫画。历史人物对话场景。古装人物面对面交谈，有对话气泡。简约白描线条，淡雅水墨背景，人物造型生动传神。古代服饰，体现人物关系。"""

    output2 = os.path.join(output_dir, f"{article_title}-02-人物对话.jpg")
    result2 = generate_image(comic2_prompt, output2)
    if not result2:
        sys.exit(1)

    # 漫画3：政策图解
    comic3_prompt = """蔡志忠漫画风格，中国古代政治漫画。展示改革措施或政策。图示化表达，分为多个板块。简约白描线条，水墨点缀，生动幽默地展示政策内容。古代中国漫画风格，通俗易懂。"""

    output3 = os.path.join(output_dir, f"{article_title}-03-政策图解.jpg")
    result3 = generate_image(comic3_prompt, output3)
    if not result3:
        sys.exit(1)

    print(f"\n完成! 为 {article_title} 生成了3张蔡志忠风格漫画")


if __name__ == '__main__':
    main()
