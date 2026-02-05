#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为历史文章生成配图的核心逻辑
"""
import sys
import json
import subprocess
import os
import re
import base64
import time

def generate_image(prompt, output_file, size="2K", ratio="16:9"):
    """使用ListenHub生成图片"""

    api_key = os.getenv('LISTENHUB_API_KEY')
    if not api_key:
        print("错误: LISTENHUB_API_KEY 环境变量未设置")
        return None

    api_url = "https://api.labnana.com/openapi/v1/images/generation"

    # 构建请求
    body = {
        "provider": "google",
        "prompt": prompt,
        "imageConfig": {
            "imageSize": size,
            "aspectRatio": ratio
        }
    }

    print(f"  生成: {os.path.basename(output_file)}")
    print(f"  提示词: {prompt[:80]}...")

    try:
        import requests
        from requests.adapters import HTTPAdapter
        from urllib3.util.retry import Retry

        # 创建session并设置重试策略
        session = requests.Session()
        retry = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('http://', adapter)
        session.mount('https://', adapter)

        # 发送请求
        response = session.post(
            api_url,
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json'
            },
            json=body,
            timeout=180
        )

        if response.status_code != 200:
            print(f"  HTTP错误: {response.status_code}")
            print(f"  响应: {response.text[:200]}")
            return None

        response_data = response.json()

    except ImportError:
        # 使用curl作为后备
        cmd = [
            'curl', '-s', '-X', 'POST',
            api_url,
            '-H', f'Authorization: Bearer {api_key}',
            '-H', 'Content-Type: application/json',
            '-d', json.dumps(body, ensure_ascii=False),
            '--max-time', '180',
            '--connect-timeout', '30'
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            print(f"  Curl错误: {result.stderr}")
            return None

        if not result.stdout:
            print("  错误: API返回空响应")
            return None

        try:
            response_data = json.loads(result.stdout)
        except json.JSONDecodeError as e:
            print(f"  JSON解析错误: {e}")
            return None

    # 提取base64图片数据
    try:
        if 'candidates' in response_data and len(response_data['candidates']) > 0:
            content = response_data['candidates'][0].get('content', {})
            parts = content.get('parts', [])
            if parts and len(parts) > 0:
                inline_data = parts[0].get('inlineData', {}) or parts[0].get('inline_data', {})
                base64_data = inline_data.get('data', '')

                if base64_data:
                    # 解码并保存图片
                    image_data = base64.b64decode(base64_data)

                    with open(output_file, 'wb') as f:
                        f.write(image_data)

                    file_size = os.path.getsize(output_file)
                    print(f"  [OK] {file_size/1024:.1f} KB")
                    return output_file

        print("  错误: 无法提取图片数据")
        return None

    except Exception as e:
        print(f"  处理错误: {e}")
        return None


def extract_keywords_for_maps(article_content):
    """从文章中提取地图相关的关键词"""

    # 地理位置关键词
    geo_patterns = [
        r'([^，。]{2,8})到([^，。]{2,8})[，约]{0,3}直线距离约(\d+)公里',
        r'([^，。]{2,8})位于([^，。]{2,8})',
        r'([^，。]{2,8})在([^，。]{2,8})[的方位]{0,3}',
    ]

    keywords = []
    for pattern in geo_patterns:
        matches = re.findall(pattern, article_content)
        keywords.extend(matches)

    # 提取地名
    place_names = re.findall(r'(临淄|曲阜|晋阳|邯郸|莒国|鲁国|齐国|晋国|卫国|楚国|秦国)', article_content)
    keywords.extend(place_names)

    return list(set(keywords))


def extract_keywords_for_comics(article_content):
    """从文章中提取适合漫画表现的关键词"""

    # 戏剧性场景
    dramatic = []
    if re.search(r'射箭|装死|伏击|谋杀|死亡', article_content):
        dramatic.append("射箭装死场景")
    if re.search(r'举荐|推荐|拜为|任命', article_content):
        dramatic.append("举荐对话场景")
    if re.search(r'改革|整顿|发展|垄断', article_content):
        dramatic.append("改革政策场景")

    return dramatic


def generate_map_images(article_title, article_content, output_dir):
    """生成3张地图类配图"""

    print("\n[地图类配图]")

    keywords = extract_keywords_for_maps(article_content)

    # 地图1：地理位置总图
    map1_prompt = f"""春秋时期历史地图，古代羊皮纸地图风格。展示{article_title}涉及的地理位置。{', '.join(keywords[:5]) if keywords else ''}。标注主要城市、国家位置。古代地图风格，水墨画，清晰标注。"""

    output1 = os.path.join(output_dir, f"{article_title}-01-地理位置.jpg")
    result1 = generate_image(map1_prompt, output1)
    if not result1:
        return False

    time.sleep(5)

    # 地图2：军事行动路线图
    map2_prompt = f"""春秋时期军事地图，古代地图风格。展示文章中的军事行动或行军路线。标注起点、终点和关键地点。用箭头表示移动方向。古代羊皮纸背景，水墨画风。"""

    output2 = os.path.join(output_dir, f"{article_title}-02-军事路线.jpg")
    result2 = generate_image(map2_prompt, output2)
    if not result2:
        return False

    time.sleep(5)

    # 地图3：政治格局图
    map3_prompt = f"""春秋时期政治地图，古代地图风格。展示文章涉及的政治格局或势力分布。标注各国、各家族的位置和关系。用不同颜色区分势力范围。古代地图风格，图示化表达。"""

    output3 = os.path.join(output_dir, f"{article_title}-03-政治格局.jpg")
    result3 = generate_image(map3_prompt, output3)
    if not result3:
        return False

    return True


def generate_comic_images(article_title, article_content, output_dir):
    """生成3张蔡志忠风格漫画配图"""

    print("\n[蔡志忠风格漫画]")

    comic_types = extract_keywords_for_comics(article_content)

    # 漫画1：关键场景
    comic1_prompt = """蔡志忠漫画风格，中国古代漫画。历史文章的关键戏剧场景。简约白描线条，水墨晕染，夸张幽默的人物表情。古代服饰，生动有趣的漫画构图。突出人物动作和表情的戏剧性。"""

    output1 = os.path.join(output_dir, f"{article_title}-04-关键场景.jpg")
    result1 = generate_image(comic1_prompt, output1)
    if not result1:
        return False

    time.sleep(5)

    # 漫画2：人物对话
    comic2_prompt = """蔡志忠漫画风格，中国古代漫画。历史人物对话场景。两个或多个古装人物面对面交谈，有对话气泡。简约白描线条，淡雅水墨背景，人物造型生动传神。古代春秋服饰，体现师徒情谊或知遇之恩。"""

    output2 = os.path.join(output_dir, f"{article_title}-05-人物对话.jpg")
    result2 = generate_image(comic2_prompt, output2)
    if not result2:
        return False

    time.sleep(5)

    # 漫画3：政策图解
    comic3_prompt = """蔡志忠漫画风格，中国古代政治漫画。展示改革措施或政策。图示化表达，分为多个板块，每个板块展示一个措施。简约白描线条，水墨点缀，生动幽默地展示政策内容。古代中国漫画风格，通俗易懂。"""

    output3 = os.path.join(output_dir, f"{article_title}-06-政策图解.jpg")
    result3 = generate_image(comic3_prompt, output3)
    if not result3:
        return False

    return True


def main():
    if len(sys.argv) < 4:
        print("用法: python generate_article_images.py <文章标题> <文章文件> <输出目录>")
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

    # 生成地图类配图
    if not generate_map_images(article_title, article_content, output_dir):
        print("\n错误: 地图类配图生成失败")
        sys.exit(1)

    time.sleep(10)

    # 生成漫画类配图
    if not generate_comic_images(article_title, article_content, output_dir):
        print("\n错误: 漫画类配图生成失败")
        sys.exit(1)

    print(f"\n完成! 为 {article_title} 生成了6张配图")
    print(f"保存在: {output_dir}")


if __name__ == '__main__':
    main()
