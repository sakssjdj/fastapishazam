from fastapi import FastAPI, UploadFile, File
from shazamio import Shazam

app = FastAPI()

@app.post("/recognize")
async def recognize(file: UploadFile = File(...)):
    shazam = Shazam()
    audio_bytes = await file.read()
    try:
        out = await shazam.recognize(audio_bytes)
        track = out.track if hasattr(out, "track") else out.get("track")
        if track:
            title = track.title if hasattr(track, "title") else track.get("title")
            artist = track.subtitle if hasattr(track, "subtitle") else track.get("subtitle")
            return {"title": title, "artist": artist}
    except Exception as e:
        return {"title": None, "artist": None, "error": str(e)}
    return {"title": None, "artist": None}
