# Wedding Invitation Website — Render-ready

This is the Flask wedding invitation website, prepared for deployment on Render.

## Publish it online

1. Extract this ZIP file.
2. Create a GitHub repository and upload **all four files** from this folder (`app.py`, `requirements.txt`, `Procfile`, and `render.yaml`).
3. Sign in to Render and choose **New + → Blueprint** (or create a Web Service connected to that GitHub repository).
4. If using Blueprint, Render reads `render.yaml`. If creating a Web Service manually, use:
   - Runtime: Python
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
5. Deploy. Render will provide a public `https://...onrender.com` address when deployment succeeds.

## Run on your own computer

```bash
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:10000` on the same computer.

The website is editable in the browser; the invitation fields update the preview and the Print / Save PDF button uses the browser's print dialog.
