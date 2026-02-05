# 历史文章配图生成器

自动为历史文章生成地图类配图和蔡志忠风格漫画。

## 功能特性

- ✅ 自动提取地理内容，生成3张地图类配图
- ✅ 识别关键场景，生成3张蔡志忠风格漫画
- ✅ 按文章名称自动组织图片到独立文件夹
- ✅ 支持批量处理多篇文章
- ✅ 2K分辨率，16:9宽屏比例

## 安装

```bash
# 1. 设置ListenHub API Key
export LISTENHUB_API_KEY='lh_sk_...'

# 2. 添加到GitHub（使用npx skills）
npx skills add https://github.com/你的用户名/history-article-images
```

## 快速开始

### 为单篇文章生成配图

```bash
# 使用skill命令
/history "为01-齐桓公继位生成配图"

# 或直接调用脚本
bash scripts/generate-article-images.sh "01-齐桓公继位" "./articles/01-齐桓公继位.txt"
```

### 批量处理多篇文章

```bash
# 创建文章列表文件
cat > articles.txt << EOF
01-齐桓公继位|./articles/01-齐桓公继位.txt
02-尊王攘夷|./articles/02-尊王攘夷.txt
03-齐国霸业终成|./articles/03-齐国霸业终成.txt
EOF

# 批量生成
bash scripts/batch-generate.sh articles.txt
```

### 仅生成地图

```bash
python scripts/generate-maps.py "01-齐桓公继位" "./articles/01-齐桓公继位.txt" "article_images/01-齐桓公继位"
```

### 仅生成漫画

```bash
python scripts/generate-comics.py "01-齐桓公继位" "./articles/01-齐桓公继位.txt" "article_images/01-齐桓公继位"
```

## 输出示例

```
article_images/
└── 01-齐桓公继位/
    ├── 01-齐桓公继位-01-地理位置.jpg     (7.0M)
    ├── 01-齐桓公继位-02-军事路线.jpg       (6.8M)
    ├── 01-齐桓公继位-03-政治格局.jpg       (7.1M)
    ├── 01-齐桓公继位-04-关键场景.jpg       (6.7M)
    ├── 01-齐桓公继位-05-人物对话.jpg       (6.1M)
    └── 01-齐桓公继位-06-政策图解.jpg       (5.9M)
```

## 图片类型说明

### 地图类配图（3张）
1. **地理位置图** - 展示各国、城市位置关系
2. **军事路线图** - 行军、进攻、撤退路线
3. **政治格局图** - 战国分布、势力范围

### 蔡志忠风格漫画（3张）
1. **关键场景** - 戏剧性时刻、转折点
2. **人物对话** - 重要对话、决策场景
3. **政策图解** - 改革措施漫画化表达

## 配图风格

- **地图类**：古代羊皮纸地图风格，水墨画，清晰标注
- **漫画类**：蔡志忠白描风格，简约线条，生动传神

## 依赖项

- Python 3.6+
- requests库（或使用curl作为后备）
- ListenHub API Key（图片生成）

## API Key 获取

访问 https://listenhub.ai/settings/api-keys 获取您的API Key。

## 常见问题

**Q: 生成速度很慢？**
A: 每张图片需要30-90秒，这是正常速度。可以批量处理并在后台运行。

**Q: 某些图片内容不符合文章？**
A: AI生成有随机性，可以重新生成，或修改scripts中的提示词模板。

**Q: 如何调整图片风格？**
A: 修改scripts/generate_article_images.py中的提示词模板，添加风格描述词。

## 更新日志

- **v1.0.0** (2026-02-05)
  - 初始版本
  - 支持地图类和蔡志忠风格漫画生成
  - 批量处理功能

## 许可证

MIT License

## 作者

光头孟历史音频制作团队
