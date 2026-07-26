# Dialogue & Lip Sync Guide

Prompt engineering techniques for natural lip sync in Sora 2 generated videos.

*Note: The API doesn't have specific dialogue or voice parameters — you write the script directly in your prompt.*

---

## Why Include Dialogue in Prompts

When your video includes a person speaking, including the dialogue script in the prompt ensures:
- Proper lip movements that match speech timing
- Natural facial expressions during dialogue
- Correct pacing for voiceover sync in post-production

---

## Dialogue Format

Include the script in both the **original language** AND **English translation** for each scene:

```
SCENE X (TIME):
[Visual description]. Character speaks to camera: '[ORIGINAL LANGUAGE DIALOGUE]' ([English translation]).
[Rest of scene description].
```

---

## Examples

### Arabic UGC Video

```
SCENE 1 (0-3 seconds):
Close-up of young Saudi woman looking frustrated at camera. She speaks directly to camera saying 'والله إني جوعانة... وتايهة وش أبي آكل' (I'm starving and lost on what to eat). Coral backdrop, warm lighting, UGC selfie framing.

SCENE 2 (3-7 seconds):
Same woman, face transforms with joy. She speaks excitedly: 'لين حلولو قالت لي: روحي هنا!' (Halulu told me go here!). Teal backdrop, big smile.
```

### English UGC Video

```
SCENE 1 (0-3 seconds):
Young woman looks at camera frustrated. She says 'Okay so I was STARVING and had no idea what to eat...' Hand on stomach, scrolling phone.

SCENE 2 (3-6 seconds):
Her face lights up. She exclaims 'Then this app told me exactly where to go!' Excited pointing at phone.
```

### Spanish Commercial

```
SCENE 1 (0-4 seconds):
Chef in modern kitchen speaks to camera: '¿Quieres el secreto de una salsa perfecta?' (Want the secret to a perfect sauce?). Confident smile, warm lighting.
```

---

## Supported Languages

Sora handles dialogue in any language. Always include:
1. **Original script** in native characters (Arabic, Chinese, Korean, etc.)
2. **English translation** in parentheses for context
3. **Timing cues** to match scene duration

---

## Tips for Better Lip Sync

| Tip | Why |
|-----|-----|
| Keep dialogue short (3-7 words per beat) | Easier for AI to match lip movements |
| Add emotion cues | "speaks excitedly", "says with relief" |
| Match dialogue length to scene duration | 3 seconds ≈ 5-8 words |
| Include pauses | "pauses, then says..." for natural rhythm |
| Reduce camera motion during dialogue | Moving camera + moving lips = drift |

---

## Post-Production Workflow

For professional results:

1. **Generate video** with dialogue in prompt (creates matching lip movements)
2. **Record actual voiceover** separately with professional mic
3. **Sync voiceover** to video in editing software (DaVinci Resolve, Premiere, CapCut)
4. The lip movements will match your recorded audio since both follow the same script

---

## Common Lip Sync Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| Lips don't match words | Dialogue too long for scene | Shorten to 3-5 words per beat |
| Drift over time | Camera movement interfering | Use static or slow camera |
| Robotic delivery | No emotion cues | Add "whispered", "laughing", etc. |
| Wrong language sounds | Missing original script | Always include native characters |
