#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
仅生成地图类配图
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_article_images import generate_image, extract_keywords_for_maps


def main():
    if len(sys.argv) < 4:
        print("用法: python generate-maps.py <文章标题> <文章文件> <输出目录>")
        sys.exit(1)

    article_title = sys.argv[1]
    article_file = sys.argv[2]
    output_dir = sys.argv[3]

    # 读取文章内容
    with open(article_file, 'r', encoding='utf-8') as f:
        article_content = f.read()

    print(f"\n处理文章: {article_title}")
    print(f"文章长度: {len(article_content)} 字符")

    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    # 生成3张地图类配图
    print("\n[生成地图类配图]")

    keywords = extract_keywords_for_maps(article_content)

    # 地图1：地理位置
    map1_prompt = f"""春秋时期历史地图，古代羊皮纸地图风格。展示{article_title}涉及的地理位置。{', '.join(keywords[:5]) if keywords else ''}。标注主要城市、国家位置。"""

    output1 = os.path.join(output_dir, f"{article_title}-01-地理位置.jpg")
    result1 = generate_image(map1_prompt, output1)
    if not result1:
        sys.exit(1)

    # 地图2：军事路线
    map2_prompt = """春秋时期军事地图，古代地图风格。展示军事行动或行军路线。标注起点、终点和关键地点。用箭头表示移动方向。"""

    output2 = os.path.join(output_dir, f"{article_title}-02-军事路线.jpg")
    result2 = generate_image(map2_prompt, output2)
    if not result2:
        sys.exit(1)

    # 地图3：政治格局
    map3_prompt = """春秋时期政治地图，古代地图风格。展示政治格局或势力分布。标注各国、各家族的位置和关系。用不同颜色区分势力范围。"""

    output3 = os.path.join(output_dir, f"{article_title}-03-政治格局.jpg")
    result3 = generate_image(map3_prompt, output3)
    if not result3:
        sys.exit(1)

    print(f"\n完成! 为 {article_title} 生成了3张地图类配图")


if __name__ == '__main__':
    main()
