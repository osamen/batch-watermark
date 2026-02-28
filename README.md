# 🎨 Batch Watermark

> Professional batch image watermarking tool with CLI, webhook API, and automation support.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

**Unlimited images • Customizable styles • Production-ready • No rate limits**

Perfect for content creators, agencies, e-commerce stores, and anyone who needs to protect their visual content at scale.

---

## ✨ Features

- 🚀 **Unlimited Processing** - No caps, no restrictions
- 🎯 **Two Watermark Modes**:
  - Single placement (corner/center)
  - Tile pattern (diagonal repeating)
- 🎨 **Full Customization** - Color, size, opacity, position, angle
- 📁 **Batch Processing** - Process entire directories recursively
- 🔌 **Multiple Interfaces**:
  - CLI (command-line)
  - Python API (import as module)
  - Webhook API (n8n integration)
- ⚡ **Fast** - PIL-based, handles 1000+ images efficiently
- 🔒 **100% Local** - No data leaves your machine
- 🆓 **Free & Open Source** - MIT licensed

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/osamen/batch-watermark.git
cd batch-watermark

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

**Corner watermark:**
```bash
python watermark.py /path/to/images \
  --text "© Your Name" \
  --position bottom-right
```

**Tile pattern:**
```bash
python watermark.py /path/to/images \
  --text "yourwebsite.com" \
  --mode tile \
  --density 3
```

---

## 📖 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get running in 2 minutes
- **[Complete Usage Guide](USAGE.md)** - All options and examples
- **[n8n Webhook Integration](N8N_WEBHOOK_GUIDE.md)** - API automation
- **[GitHub Setup Guide](GITHUB_SETUP.md)** - Publishing instructions

---

## 💡 Use Cases

✅ **Carousel Branding** - Auto-watermark social media carousels  
✅ **Client Previews** - Add "PREVIEW" stamp for approval workflows  
✅ **E-commerce Protection** - Brand product photos automatically  
✅ **Sensitive Documents** - "CONFIDENTIAL" stamps  
✅ **Social Media Branding** - Auto-brand all posts  
✅ **Watch Folder** - Auto-watermark on file save  
✅ **Cron Automation** - Daily batch watermarking  

---

## 🎯 Examples

### 1. Corner Watermark
```bash
python watermark.py ./images \
  --text "© Islam Amin" \
  --mode single \
  --position bottom-right \
  --opacity 30 \
  --size 24 \
  --color white
```

**Result:**
<img src="examples/sample_corner_watermark.png" width="400" alt="Corner watermark example">

### 2. Tile Pattern
```bash
python watermark.py ./images \
  --text "marginandmedia.com" \
  --mode tile \
  --density 3 \
  --opacity 15 \
  --angle -30
```

**Result:**
<img src="examples/sample_tile_watermark.png" width="400" alt="Tile watermark example">

### 3. Draft Stamp
```bash
python watermark.py ./images \
  --text "DRAFT" \
  --mode single \
  --position center \
  --size 72 \
  --color red \
  --opacity 30
```

---

## 🔧 All Options

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--text` | © Your Brand | Watermark text |
| `--mode` | single | `single` or `tile` |
| `--position` | bottom-right | `bottom-right`, `bottom-left`, `top-right`, `top-left`, `center` |
| `--opacity` | 30 | 0-100 (transparency %) |
| `--size` | 24 | Font size in pixels |
| `--color` | white | Color name or hex (#FFFFFF) |
| `--angle` | 0 | Rotation angle (-90 to 90) |
| `--density` | 2 | Tile repetitions (tile mode only) |
| `--recursive` | false | Process subdirectories |
| `--output` | ./watermarked | Output directory |

---

## 🔌 Integration

### Python API
```python
from watermark import apply_watermark

apply_watermark(
    input_path='./images',
    text='© Islam Amin',
    position='bottom-right',
    opacity=30
)
```

### n8n Webhook
```bash
curl -X POST http://your-server:32768/webhook/watermark \
  -H "Content-Type: application/json" \
  -d '{
    "image_url": "https://example.com/image.jpg",
    "text": "© Your Name"
  }'
```

See [N8N_WEBHOOK_GUIDE.md](N8N_WEBHOOK_GUIDE.md) for full API docs.

---

## 📊 Performance

- **Speed:** ~100-200 images/minute (depending on size)
- **Memory:** Processes one image at a time (low memory footprint)
- **Formats:** JPG, PNG, WebP, BMP, TIFF

---

## 🆚 vs Other Tools

| Feature | Batch Watermark | jiashuiyin.com | Watermarkly | Photoshop |
|---------|----------------|----------------|-------------|-----------|
| **Price** | Free | Free (20 limit) | $29/mo | $22/mo |
| **Image Limit** | Unlimited | 20 | 50/batch | Unlimited |
| **Automation** | ✅ CLI, API | ❌ | ❌ | Limited |
| **Privacy** | 100% local | Cloud | Cloud | Local |
| **Customization** | Full | Limited | Medium | Full |
| **Batch Speed** | Fast | Slow | Medium | Manual |

---

## 🤝 Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Ideas for contributions:**
- [ ] GUI interface
- [ ] Image position watermarks (logo placement)
- [ ] Video watermarking support
- [ ] Docker container
- [ ] Cloud deployment guide

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

---

## 🙏 Credits

Created by **Islam Amin** ([@osamen](https://github.com/osamen))

Built with:
- [Pillow](https://python-pillow.org/) - Image processing
- [Python](https://www.python.org/) - Core language

---

## 🔗 Links

- **Repository:** https://github.com/osamen/batch-watermark
- **Issues:** https://github.com/osamen/batch-watermark/issues
- **Author:** https://github.com/osamen

---

**⭐ Star this repo if you find it useful!**
