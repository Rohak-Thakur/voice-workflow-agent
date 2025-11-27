import asyncio
from agent_core.voice_agent import transcribe_audio_file
from agent_core.intent_agent import parse_intent
from agent_core.orchestrator_agent import orchestrate
from utils.logger import logger

def run_demo(audio_file: str):
    # 1. STT
    transcription = transcribe_audio_file(audio_file)
    print("Transcription:", transcription)
    # 2. Intent parse
    parsed = parse_intent(transcription)
    print("Parsed intent:", parsed)
    # 3. Orchestrate (async)
    res = asyncio.run(orchestrate(parsed))
    print("Result:", res)

if __name__ == "__main__":
    # demo: pass path to an audio file (or use stub)
    run_demo("audio/sample.wav")
