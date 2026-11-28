
import os
import shutil
from gradio_client import Client


def generate_music(mood, genre, bpm, duration, filename):

    # Create a detailed AI music prompt
    mood_descriptions = {
        "Happy": "joyful, uplifting, bright and positive atmosphere",
        "Sad": "melancholic, emotional, heartfelt and reflective atmosphere",
        "Relaxed": "calm, peaceful, soothing and relaxing atmosphere",
        "Energetic": "powerful, energetic, dynamic and exciting atmosphere",
        "Dreamy": "dreamy, ethereal, magical and atmospheric soundscape"
    }

    genre_descriptions = {
        "Classical": "beautiful orchestral classical music",
        "Ambient": "ambient atmospheric soundscape",
        "Electronic": "modern electronic music with rich synthesizers",
        "Jazz": "smooth sophisticated jazz instrumental",
        "Cinematic": "cinematic film score with emotional orchestral layers"
    }

    mood_text = mood_descriptions.get(mood, mood)
    genre_text = genre_descriptions.get(genre, genre)

    prompt = (
        f"Create a high quality {genre_text}, "
        f"with a {mood_text}. "
        f"Tempo {bpm} BPM. "
        "Beautiful musical composition, rich harmonies, "
        "professional production, immersive sound, "
        "natural transitions, carefully layered instruments, "
        "cinematic depth, coherent musical structure, "
        "high quality soundtrack. "
        "No abrupt ending."
    )

    print("Connecting to ACE Music Studio AI...")

    client = Client("techfreakworm/ACE-Music-Studio")

    print("Generating AI music...")
    print("Prompt:", prompt)

    result = client.predict(
        prompt=prompt,
        lyrics="",
        duration_s=duration,
        instrumental_label="Instrumental",
        adv_inference_steps=27,
        adv_guidance_scale=7,
        adv_infer_method="ode",
        adv_seed=-1,
        adv_cfg_interval_start=0,
        adv_cfg_interval_end=1,
        adv_shift=1,
        adv_use_adg=False,
        adv_thinking=True,
        adv_use_cot_caption=True,
        adv_use_cot_metas=True,
        adv_use_cot_language=True,
        adv_lm_temperature=0.85,
        adv_lm_top_p=0.9,
        adv_lm_top_k=0,
        adv_lm_cfg_scale=2,
        adv_lm_negative_prompt="NO USER INPUT",
        adv_bpm=bpm,
        adv_keyscale="",
        adv_timesignature="",
        adv_vocal_language="unknown",
        api_name="/on_generate_click"
    )

    generated_audio = result[0]

    if not generated_audio or not os.path.exists(generated_audio):
        raise RuntimeError("AI did not return a valid audio file.")

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    shutil.copy2(generated_audio, filename)

    print("AI music saved successfully:", filename)

    return {
        "success": True,
        "message": "AI music generated successfully!"
    }
