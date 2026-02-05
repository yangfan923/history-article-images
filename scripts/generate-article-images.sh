#!/usr/bin/env bash
# 为单篇历史文章生成配图（地图类+蔡志忠风格漫画）

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 检查参数
if [ $# -lt 2 ]; then
    echo "用法: $0 <文章标题> <文章文件路径>"
    echo ""
    echo "示例:"
    echo "  $0 '01-齐桓公继位' './articles/01-齐桓公继位.txt'"
    exit 1
fi

ARTICLE_TITLE="$1"
ARTICLE_FILE="$2"

# 检查文件是否存在
if [ ! -f "$ARTICLE_FILE" ]; then
    echo "错误: 找不到文件 $ARTICLE_FILE"
    exit 1
fi

# 检查API Key
if [ -z "$LISTENHUB_API_KEY" ]; then
    echo "错误: LISTENHUB_API_KEY 环境变量未设置"
    echo ""
    echo "请先设置API Key:"
    echo "  export LISTENHUB_API_KEY='your-api-key-here'"
    echo ""
    echo "获取API Key: https://listenhub.ai/settings/api-keys"
    exit 1
fi

echo "========================================"
echo "  为文章生成配图"
echo "========================================"
echo "文章标题: $ARTICLE_TITLE"
echo "文章文件: $ARTICLE_FILE"
echo ""

# 创建输出目录
OUTPUT_DIR="article_images/${ARTICLE_TITLE}"
mkdir -p "$OUTPUT_DIR"

echo "输出目录: $OUTPUT_DIR"
echo ""

# 调用Python脚本生成配图
python3 "$SCRIPT_DIR/generate_article_images.py" "$ARTICLE_TITLE" "$ARTICLE_FILE" "$OUTPUT_DIR"

echo ""
echo "========================================"
echo "  生成完成！"
echo "========================================"
echo ""
echo "图片保存在: $OUTPUT_DIR"
ls -lh "$OUTPUT_DIR"/*.jpg 2>/dev/null | awk '{print "  " $9 " (" $5 ")"}'
