# Watermarking Integration Guide

## 1. Carousel Pipeline Integration

### Option A: Auto-watermark All Slides

Add to `pipelines/carousel/render_carousel.py` before PDF generation:

```python
# After generating all slides, watermark them
import subprocess

subprocess.run([
    "python3",
    "/root/.openclaw/workspace/pipelines/watermark/batch_watermark.py",
    temp_dir,  # Directory with slide images
    "--text", "marginandmedia.com",
    "--mode", "single",
    "--position", "bottom-right",
    "--opacity", "60",
    "--color", "#4ADE80"
])
```

### Option B: Watermark Only When Requested

Add `watermark` config option:

```json
{
  "language": "ar",
  "output_path": "/tmp/carousel.pdf",
  "watermark": {
    "enabled": true,
    "text": "© Islam Amin",
    "mode": "single",
    "position": "bottom-right",
    "opacity": 70
  },
  "slides": [...]
}
```

Then in script:

```python
if config.get('watermark', {}).get('enabled'):
    wm = config['watermark']
    subprocess.run([
        "python3",
        "/root/.openclaw/workspace/pipelines/watermark/batch_watermark.py",
        temp_dir,
        "--text", wm.get('text', '© Islam Amin'),
        "--mode", wm.get('mode', 'single'),
        "--position", wm.get('position', 'bottom-right'),
        "--opacity", str(wm.get('opacity', 70))
    ])
```

## 2. n8n Workflow Integration

### Add Watermark Node

```json
{
  "parameters": {
    "command": "python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py {{ $json.image_dir }} --text '{{ $json.watermark_text }}' --mode {{ $json.watermark_mode }} --opacity {{ $json.watermark_opacity }}"
  },
  "name": "Add Watermark",
  "type": "n8n-nodes-base.executeCommand",
  "position": [750, 300]
}
```

Insert between image generation and carousel rendering:
```
Generate Images → Add Watermark → Render Carousel → Email
```

## 3. Client Preview Workflow

### Auto-watermark Client Previews

```bash
#!/bin/bash
# Auto-watermark when moving to client preview folder

SOURCE_DIR="/root/work/client_projects"
PREVIEW_DIR="/root/work/client_previews"

# Copy and watermark
cp -r "$SOURCE_DIR"/* "$PREVIEW_DIR/"

python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py \
  "$PREVIEW_DIR" \
  --text "PREVIEW - NOT FOR DISTRIBUTION" \
  --mode tile \
  --density 2 \
  --opacity 25 \
  --color gray \
  --recursive
```

## 4. Product Image Protection (E-commerce)

### Batch Watermark Product Catalog

```bash
#!/bin/bash
# Watermark all product images before uploading to store

PRODUCTS_DIR="/root/ecommerce/product_images"
WATERMARKED_DIR="/root/ecommerce/product_images_watermarked"

python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py \
  "$PRODUCTS_DIR" \
  --output "$WATERMARKED_DIR" \
  --text "© YourBrand 2026" \
  --mode single \
  --position bottom-right \
  --opacity 60 \
  --size 36 \
  --recursive

echo "✅ Watermarked products ready for upload: $WATERMARKED_DIR"
```

## 5. Watch Folder (Auto-watermark on Save)

### Using inotify-tools

```bash
#!/bin/bash
# Install: apt-get install inotify-tools

WATCH_DIR="/root/incoming_images"
OUTPUT_DIR="/root/watermarked_images"

inotifywait -m "$WATCH_DIR" -e create -e moved_to |
  while read path action file; do
    if [[ "$file" =~ \.(jpg|jpeg|png)$ ]]; then
      echo "🎨 New image detected: $file"
      
      # Wait for file to finish writing
      sleep 1
      
      # Watermark single file
      python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py \
        "$WATCH_DIR" \
        --output "$OUTPUT_DIR" \
        --text "© Islam Amin" \
        --mode single \
        --position bottom-right
      
      echo "✅ Watermarked: $file"
    fi
  done
```

### As systemd service

Create `/etc/systemd/system/auto-watermark.service`:

```ini
[Unit]
Description=Auto-watermark incoming images
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root
ExecStart=/root/auto_watermark_watch.sh
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable:
```bash
systemctl enable auto-watermark
systemctl start auto-watermark
```

## 6. Cron Job (Daily Batch)

### Watermark Daily Content

```bash
# Add to crontab: crontab -e

# Every day at 2 AM, watermark yesterday's content
0 2 * * * python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py /root/daily_content --text "© Islam Amin $(date +\%Y)" --mode single --position bottom-right --output /root/daily_content_watermarked
```

## 7. Python Script Integration

### Direct Import

```python
import sys
sys.path.append('/root/.openclaw/workspace/pipelines/watermark')
from batch_watermark import WatermarkTool

# Create tool
tool = WatermarkTool(
    text="© Islam Amin",
    mode='single',
    position='bottom-right',
    opacity=70
)

# Watermark single image
tool.apply('/tmp/image.png', '/tmp/image_watermarked.png')

# Batch process
tool.batch_process('/tmp/images', '/tmp/images_watermarked')
```

### As Module

```python
from pathlib import Path
from batch_watermark import WatermarkTool

def watermark_carousel_slides(slide_dir, output_dir):
    """Watermark all carousel slides"""
    
    tool = WatermarkTool(
        text="marginandmedia.com",
        mode='single',
        position='bottom-center',
        color='#4ADE80',
        opacity=80,
        font_size=42
    )
    
    processed = tool.batch_process(slide_dir, output_dir)
    
    return processed
```

## 8. MarginAndMedia Client Service

### Workflow for Clients

```bash
#!/bin/bash
# client_watermark.sh - Watermark client deliverables

CLIENT_NAME="$1"
PROJECT_DIR="/root/clients/$CLIENT_NAME/final_deliverables"
PREVIEW_DIR="/root/clients/$CLIENT_NAME/preview_with_watermark"

if [ -z "$CLIENT_NAME" ]; then
  echo "Usage: ./client_watermark.sh <client_name>"
  exit 1
fi

echo "🎨 Creating watermarked preview for: $CLIENT_NAME"

python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py \
  "$PROJECT_DIR" \
  --output "$PREVIEW_DIR" \
  --text "PREVIEW - $CLIENT_NAME - DO NOT DISTRIBUTE" \
  --mode tile \
  --density 2.5 \
  --opacity 30 \
  --color gray \
  --recursive

echo "✅ Preview ready: $PREVIEW_DIR"
echo "📧 Ready to send to client for approval"
```

## 9. Sensitive Document Protection

### Auto-stamp Confidential Documents

```bash
#!/bin/bash
# confidential_stamp.sh

DOCS_DIR="$1"

python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py \
  "$DOCS_DIR" \
  --text "CONFIDENTIAL - INTERNAL USE ONLY" \
  --mode single \
  --position top-center \
  --color red \
  --size 96 \
  --opacity 50 \
  --recursive

echo "✅ Documents stamped as CONFIDENTIAL"
```

## 10. Social Media Auto-branding

### Add Brand to All Social Posts

```bash
#!/bin/bash
# Brand all social media images before posting

SOCIAL_QUEUE="/root/social_media/queue"
BRANDED_OUTPUT="/root/social_media/branded"

python3 /root/.openclaw/workspace/pipelines/watermark/batch_watermark.py \
  "$SOCIAL_QUEUE" \
  --output "$BRANDED_OUTPUT" \
  --text "Islam Amin | FP&A × AI" \
  --mode single \
  --position bottom-right \
  --opacity 75 \
  --size 42 \
  --color white

echo "✅ Branded posts ready: $BRANDED_OUTPUT"
```

## Tips for Integration

1. **Test first**: Always run on 1-2 sample images before batch
2. **Backup originals**: Never watermark in-place without backups
3. **Output directory**: Always specify `--output` to preserve originals
4. **Opacity**: Start at 50-70% for visibility without overwhelming
5. **Position**: `bottom-right` is safest (rarely crops content)
6. **Color**: Match brand colors (#4ADE80 for green accent theme)
7. **Recursive**: Use `-r` for deep folder structures
8. **Error handling**: Check exit code in scripts for automation

## Common Patterns

### Pattern 1: Draft → Final

```bash
# Draft version (heavy watermark)
python3 batch_watermark.py /tmp/draft --text "DRAFT" --opacity 40 --size 96

# Final version (subtle brand)
python3 batch_watermark.py /tmp/final --text "© Brand" --opacity 60 --position bottom-right
```

### Pattern 2: Client Approval Workflow

```bash
# Step 1: Create preview
python3 batch_watermark.py /tmp/project --text "PREVIEW - AWAITING APPROVAL" --mode tile --density 2

# Step 2: After approval, final version
python3 batch_watermark.py /tmp/project --text "© YourBrand" --mode single --position bottom-right
```

### Pattern 3: Multi-tier Protection

```bash
# Public version (light watermark)
python3 batch_watermark.py /tmp/public --text "© Brand" --opacity 50

# Preview version (medium watermark)
python3 batch_watermark.py /tmp/preview --text "PREVIEW" --opacity 30 --mode tile

# Internal version (heavy watermark)
python3 batch_watermark.py /tmp/internal --text "INTERNAL - CONFIDENTIAL" --opacity 60 --mode tile --density 1.5
```
