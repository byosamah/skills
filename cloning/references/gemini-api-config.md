# Gemini API Configuration

## API Credentials

```bash
# Set via environment variable (required)
export GEMINI_API_KEY="your-key-here"

# Get a key at: https://aistudio.google.com/apikey
```

```python
# The script reads from environment - no hardcoded keys!
API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
```

## Available Models

| Model ID | Best For | Notes |
|----------|----------|-------|
| `gemini-3-pro-preview` | Complex sites (7+ sections) | Higher quality, slower |
| `gemini-3-flash-preview` | Simple sites (1-3 sections) | Faster, may be incomplete |

## Prompt Template

The prompt MUST start with:
```
Build me an app with screens that look like this. You can hotlink images from the HTML. Clone it 100%.
```

Then include:
1. Design tokens JSON
2. HTML structure
3. Requirements (Next.js, Tailwind, responsive, TypeScript)

## Request Format

Build multimodal request with:
- Text prompt (design tokens + HTML + instructions)
- All screenshots as base64 `inline_data`

See `scripts/gemini_api.py` for full implementation.

## Output Parsing

Gemini returns code blocks in format:
```
```filepath:/path/to/file.tsx
// content
```
```

Parse and save to output folder structure:
```
{output_folder}/
├── package.json
├── tailwind.config.js
├── next.config.js
├── app/
│   ├── layout.tsx
│   ├── page.tsx
│   ├── globals.css
│   └── components/
├── public/
└── _cloning-artifacts/
    ├── screenshots/
    ├── source.html
    └── design-tokens.json
```
