#!/usr/bin/env bash
# 批量为历史文章生成配图

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 检查参数
if [ $# -lt 1 ]; then
    echo "用法: $0 <文章列表文件>"
    echo ""
    echo "文章列表文件格式（每行一篇文章）:"
    echo "  01-齐桓公继位|./articles/01-齐桓公继位.txt"
    echo "  02-尊王攘夷|./articles/02-尊王攘夷.txt"
    exit 1
fi

ARTICLE_LIST="$1"

# 检查文件是否存在
if [ ! -f "$ARTICLE_LIST" ]; then
    echo "错误: 找不到文件 $ARTICLE_LIST"
    exit 1
fi

# 检查API Key
if [ -z "$LISTENHUB_API_KEY" ]; then
    echo "错误: LISTENHUB_API_KEY 环境变量未设置"
    echo ""
    echo "请先设置API Key:"
    echo "  export LISTENHUB_API_KEY='your-api-key-here'"
    exit 1
fi

echo "========================================"
echo "  批量生成历史文章配图"
echo "========================================"
echo "文章列表: $ARTICLE_LIST"
echo ""

# 统计文章数量
total=$(wc -l < "$ARTICLE_LIST")
echo "待处理文章: $total 篇"
echo ""

# 逐行处理文章列表
current=0
while IFS='|' read -r title file_path; do
    # 跳过空行和注释
    [[ -z "$title" || "$title" =~ ^#.*$ ]] && continue

    current=$((current + 1))
    echo ""
    echo "========================================"
    echo "[$current/$total] 处理: $title"
    echo "========================================"

    # 检查文件是否存在
    if [ ! -f "$file_path" ]; then
        echo "警告: 文件不存在 - $file_path"
        echo "跳过..."
        continue
    fi

    # 调用生成脚本
    bash "$SCRIPT_DIR/generate-article-images.sh" "$title" "$file_path"

    echo ""
    echo "✓ $title 处理完成"
    echo ""
done

echo ""
echo "========================================"
echo "  批量处理完成！"
echo "========================================"
echo ""
echo "所有图片已保存在 article_images/ 目录下"
