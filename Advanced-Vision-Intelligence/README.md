# Advanced Vision Intelligence

## Project Overview
A state-of-the-art forensic video analysis system. It leverages Google Gemini's multimodal capabilities to perform high-accuracy attribution and semantic discovery across complex video asset libraries.

## The Strategy
As video data explodes, manual review becomes impossible. The **Advanced Vision Intelligence** strategy focuses on:
- **Multimodal Video Fingerprinting**: Transforming holistic visual data into dense semantic descriptions.
- **Frame-Accurate Attribution**: Moving beyond metadata matching to identify exact source-to-master overlaps using visual micro-anchors (shifts, blinks, shadows).
- **Two-Stage Analysis Cycle**: First extracting a semantic "master profile," then using that profile as a reference for granular forensic matching across dozens of source clips.

## Technical Highlights
- **Staging & Verification Lifecycle**: Sophisticated upload-and-verify logic to handle large file volumes in the Gemini sandbox.
- **Forensic Prompt Orchestration**: A structured prompt library designed specifically for forensic alignment and semantic extraction.
- **Scalable Source Mapping**: An engine optimized to process a "master" asset against an arbitrary number of "source" clips in a single analysis pass.

## Usage
1. Provide your `VISION_SERVICE_API_KEY` in the environment.
2. Place your master video and source clips in the `data/` directory.
3. Run the analysis engine:
   ```bash
   python src/vision_engine.py
   ```

## Setup
- Python 3.10+
- `google-genai` SDK
- Environment variables: `VISION_SERVICE_API_KEY`, `VISION_MODEL_ID`
