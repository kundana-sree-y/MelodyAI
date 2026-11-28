
from gradio_client import Client

print("Connecting to ACE Music Studio...")

client = Client("techfreakworm/ACE-Music-Studio")

print("Generating music. Please wait...")

result = client.predict(
    prompt="Beautiful cinematic instrumental soundtrack, emotional piano, warm strings, ambient pads, inspiring film score, smooth transitions, dreamy atmosphere",
    lyrics="",
    duration_s=30,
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
    adv_bpm=100,
    adv_keyscale="",
    adv_timesignature="",
    adv_vocal_language="unknown",
    api_name="/on_generate_click"
)

audio_path = result[0]

print("\nMusic generated successfully!")
print("Audio file:", audio_path)
