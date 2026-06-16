# =============================================================================
# Vision Intelligence System - Core Engine
# =============================================================================

import os
import time
from pathlib import Path

try:
    from dotenv import load_dotenv
    HAS_DOTENV = True
except ImportError:
    HAS_DOTENV = False

try:
    from google import genai
    from google.genai import types
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False

def manual_load_dotenv(path=".env"):
    if os.path.exists(path):
        with open(path, "r") as f:
            for line in f:
                if "=" in line and not line.startswith("#"):
                    key, val = line.strip().split("=", 1)
                    os.environ[key] = val.strip("'").strip('"')

if HAS_DOTENV:
    load_dotenv()
else:
    manual_load_dotenv()

from prompts import SEMANTIC_ANALYSIS_PROMPT, FORENSIC_ATTRIBUTION_PROMPT

class VisionIntelligenceEngine:
    def __init__(self, api_key: str = None):
        if not HAS_GENAI:
            raise ImportError("Google Generative AI SDK not found. Install 'google-genai' to use this system.")
        key = api_key or os.getenv('VISION_SERVICE_API_KEY')
        if not key:
            raise ValueError("API Key missing. Set VISION_SERVICE_API_KEY in .env")
        self.client = genai.Client(api_key=key.strip())
        self.model_id = os.getenv('VISION_MODEL_ID', 'gemini-2.0-flash-exp')

    def upload_and_wait(self, file_path: str):
        """Uploads a file and waits for it to reach the ACTIVE state."""
        print(f"[Engine] Uploading {os.path.basename(file_path)}...")
        ref = self.client.files.upload(file=file_path)
        
        while self.client.files.get(name=ref.name).state.name != "ACTIVE":
            print(".", end="", flush=True)
            time.sleep(2)
        print(f"\n[Engine] {os.path.basename(file_path)} is now ACTIVE.")
        return ref

    def analyze_master_asset(self, master_ref):
        """Extracts a semantic fingerprint from the master asset."""
        print("[Engine] Analyzing Master Asset semantics...")
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=[SEMANTIC_ANALYSIS_PROMPT, master_ref],
            config=types.GenerateContentConfig(temperature=0.0)
        )
        return response.text

    def run_forensic_attribution(self, master_ref, source_refs, master_fingerprint: str):
        """Performs frame-accurate attribution of source clips to the master asset."""
        print("[Engine] Running forensic attribution cycle...")
        
        user_instruct = f"""
        MASTER_ASSET: [Analyzed]
        SOURCE_CLIPS: [Available for Comparison]
        REFERENCE FINGERPRINT: {master_fingerprint}
        """
        
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=[FORENSIC_ATTRIBUTION_PROMPT, user_instruct, master_ref] + source_refs,
            config=types.GenerateContentConfig(
                system_instruction="You are a Forensic Video Analytics Engine. Perform exact frame-match attribution.",
                temperature=0.0
            )
        )
        return response.text

def main():
    # Demonstrative Workflow
    try:
        engine = VisionIntelligenceEngine()
        
        # Define paths generically
        master_path = os.getenv("MASTER_ASSET_PATH", "data/master_sample.mp4")
        clip_paths = [str(p) for p in Path("data/clips").glob("*.mp4")]
        
        if not os.path.exists(master_path):
            print("[WARNING] Master asset not found. Please provide a path for analysis.")
            return

        # 1. Process Master
        master_ref = engine.upload_and_wait(master_path)
        fingerprint = engine.analyze_master_asset(master_ref)
        print("\n--- MASTER ASSET FINGERPRINT ---")
        print(fingerprint)

        # 2. Process Clips
        clip_refs = [engine.upload_and_wait(cp) for cp in clip_paths] if clip_paths else []
        
        if clip_refs:
            report = engine.run_forensic_attribution(master_ref, clip_refs, fingerprint)
            print("\n--- FINAL FORENSIC REPORT ---")
            print(report)

    except Exception as e:
        print(f"[ERROR] Engine fault: {e}")

if __name__ == "__main__":
    main()
