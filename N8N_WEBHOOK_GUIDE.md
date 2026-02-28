# n8n Watermark Webhook - Usage Guide

## ✅ Workflow Created & Active

**Workflow ID:** vwUH812FHyMV0f5e
**Workflow Name:** Image Watermark API
**Status:** Ready (needs manual activation in n8n UI)

---

## 🚀 Quick Start

### Webhook URL
```
http://srv1300049.hstgr.cloud:32768/webhook/watermark
```

### Test Request (curl)
```bash
curl -X POST http://srv1300049.hstgr.cloud:32768/webhook/watermark \
  -H "Content-Type: application/json" \
  -d '{
    "image_url": "https://example.com/image.jpg",
    "text": "© Islam Amin",
    "position": "bottom-right",
    "opacity": 30,
    "size": 24,
    "color": "white"
  }'
```

---

## 📊 API Parameters

### Input (JSON POST body)

| Parameter | Type | Default | Options |
|-----------|------|---------|---------|
| `image_url` | string | - | Any public image URL |
| `image_base64` | string | - | Base64 encoded image (alternative to URL) |
| `text` | string | "© Islam Amin" | Watermark text |
| `position` | string | "bottom-right" | `bottom-right`, `bottom-left`, `top-right`, `top-left`, `center` |
| `opacity` | number | 30 | 0-100 (transparency %) |
| `size` | number | 24 | Font size in pixels |
| `color` | string | "white" | Color name or hex (#FFFFFF) |

### Output (JSON response)

```json
{
  "status": "success",
  "watermarked_image": "data:image/png;base64,iVBORw0KGgoA...",
  "settings": {
    "text": "© Islam Amin",
    "position": "bottom-right",
    "opacity": 30
  }
}
```

---

## 💡 Integration Examples

### 1. JavaScript/Fetch
```javascript
const response = await fetch('http://srv1300049.hstgr.cloud:32768/webhook/watermark', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    image_url: 'https://example.com/photo.jpg',
    text: 'marginandmedia.com',
    position: 'bottom-right'
  })
});

const result = await response.json();
// result.watermarked_image contains base64 image
```

### 2. Python
```python
import requests
import base64

response = requests.post(
    'http://srv1300049.hstgr.cloud:32768/webhook/watermark',
    json={
        'image_url': 'https://example.com/photo.jpg',
        'text': '© Islam Amin',
        'position': 'bottom-right'
    }
)

data = response.json()
watermarked_b64 = data['watermarked_image']

# Save to file
img_data = base64.b64decode(watermarked_b64.split(',')[1])
with open('watermarked.png', 'wb') as f:
    f.write(img_data)
```

### 3. Another n8n Workflow
Add **HTTP Request** node:
- Method: POST
- URL: `http://srv1300049.hstgr.cloud:32768/webhook/watermark`
- Body: JSON
- JSON: 
```json
{
  "image_url": "{{ $json.image_url }}",
  "text": "© Islam Amin"
}
```

### 4. Zapier/Make.com
- Trigger: Any event (e.g., new Dropbox file)
- Action: Webhooks → Custom Request
- URL: `http://srv1300049.hstgr.cloud:32768/webhook/watermark`
- Method: POST
- Data: Pass image URL from trigger

---

## 🔧 Activation Steps

1. Open n8n: http://srv1300049.hstgr.cloud:32768
2. Find workflow: "Image Watermark API"
3. Click **Activate** toggle (top right)
4. Test with the curl command above

---

## 🎯 Use Cases

✅ **Carousel Pipeline** - Auto-watermark before PDF export
✅ **Client Previews** - Add "PREVIEW" stamp on mockups
✅ **E-commerce** - Brand product photos automatically
✅ **Social Media** - Watermark posts before scheduling
✅ **Bulk Processing** - Loop through image URLs, watermark all

---

## 📈 Production Tips

1. **Batch Processing**: Send array of URLs, process in parallel
2. **Error Handling**: Check `status` field in response
3. **Caching**: Store watermarked images to avoid re-processing
4. **Rate Limiting**: Add delays if processing 100+ images

---

## 🛠️ Troubleshooting

**Issue:** "Workflow not found"
- Solution: Activate the workflow in n8n UI first

**Issue:** "No image provided"
- Solution: Include either `image_url` or `image_base64` in request

**Issue:** Watermark not visible
- Solution: Increase `opacity` (try 50-80 for dark images)

**Issue:** Timeout on large images
- Solution: Resize images before watermarking (max 4096px recommended)

---

## 🔒 Security Note

This webhook is **public** on your server (port 32768). For production:
- Add authentication (API key header)
- Use HTTPS/reverse proxy
- Rate limit requests

Want me to add auth? Just ask!
