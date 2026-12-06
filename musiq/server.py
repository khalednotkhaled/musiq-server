from fastapi import FastAPI, HTTPException
import yt_dlp

app = FastAPI()

@app.get("/search")
def search_tracks(q: str, limit: int = 15):
    opts = {"quiet": True, "extract_flat": True, "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"ytsearch{limit}:{q} official audio", download=False)
        results = []
        for e in info.get("entries", []):
            if not e:
                continue
            results.append({
                "id": e.get("id"),
                "title": e.get("title", "Unknown"),
                "artist": e.get("uploader", "Unknown Artist"),
                "duration": e.get("duration") or 180,
                "artwork": f"https://i.ytimg.com/vi/{e.get('id')}/hqdefault.jpg"
            })
        return {"results": results}

@app.get("/stream/{video_id}")
def get_stream(video_id: str):
    opts = {"quiet": True, "format": "bestaudio[ext=m4a]/bestaudio"}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=False)
        if not info or "url" not in info:
            raise HTTPException(status_code=404, detail="Stream not found")
        return {"stream_url": info["url"]}
