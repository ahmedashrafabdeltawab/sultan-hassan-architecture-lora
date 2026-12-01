# test_images/

Five prompt folders x four fixed seeds (1001-1004) = 20 images.
**Status: folders are placeholders; images are generated on a GPU host after
training** with:

```bash
python scripts/generate_test_set.py
```

Exact prompt/seed/filename contract: `documentation/prompts_and_seeds.txt`.
Folder 05 uses the prompt WITHOUT the trigger token (style-bleed test).
