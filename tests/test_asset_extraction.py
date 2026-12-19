"""Asset extraction should prefer saved outputs over temp previews.

Some nodes (e.g. VoxCPM2_TTS) emit a temp preview file alongside the
workflow's SaveAudio output. The client must return the saved asset.
"""
from comfyui_client import ComfyUIClient


def _client():
    client = ComfyUIClient.__new__(ComfyUIClient)
    client.base_url = "http://comfy.example:8188"
    return client


def test_prefers_output_over_temp_preview():
    outputs = {
        "1": {"audio": [{"filename": "ComfyUI_temp_x.flac", "subfolder": "", "type": "temp"}]},
        "2": {"audio": [{"filename": "voxcpm2_tts_00001.mp3", "subfolder": "audio", "type": "output"}]},
    }
    info = _client()._extract_first_asset_info(outputs, ("audio", "audios", "sound", "files"))
    assert info["filename"] == "voxcpm2_tts_00001.mp3"
    assert info["type"] == "output"
    assert info["asset_url"].endswith("filename=voxcpm2_tts_00001.mp3&subfolder=audio&type=output")


def test_falls_back_to_temp_when_no_output():
    outputs = {"1": {"audio": [{"filename": "only_temp.flac", "subfolder": "", "type": "temp"}]}}
    info = _client()._extract_first_asset_info(outputs, ("audio",))
    assert info["filename"] == "only_temp.flac"
    assert info["type"] == "temp"
