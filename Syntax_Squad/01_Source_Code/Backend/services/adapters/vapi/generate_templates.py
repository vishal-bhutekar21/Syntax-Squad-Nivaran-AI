"""Generate placeholder-only Vapi configuration from the actual adapter schemas. No network."""
import json
from pathlib import Path

from vapi_adapter.bridge import TOOLS

HERE = Path(__file__).resolve().parent
DESCRIPTIONS = {
    "nivaran_start": "Open exactly one anonymous civic draft as soon as the caller describes a new issue. Include every issue/location detail already spoken in text; language_code is en, hi or mr. Wait for the result, then ask the first unanswered question. Never send contact details or a draft ID. Do not call again for the same complaint.",
    "nivaran_reply": "Save EVERY substantive follow-up answer to the current call's draft before asking the next question. Put all newly spoken issue/location details in text. Wait for the result and ask one remaining question. Do not call for greetings, repeat requests, corrections to a ready draft, or submission consent. Does not submit a grievance.",
    "nivaran_edit": "Save only the caller's explicit corrections to existing draft fields. Omit unchanged fields. Invalidates previous review/confirmation; review again after success. Never invent category or urgency values.",
    "nivaran_review": "Get the ready draft to read aloud warmly, then ask the caller to confirm with Yes, Haan (हाँ), or Ho (हो). Does not submit.",
    "nivaran_confirm": "Submit only after a separate review and a fresh caller confirmation (Yes / हाँ / हो or full phrase) verified from the final transcript. No Boolean or tokens accepted.",
}
SERVER = {"url": "https://YOUR_ADAPTER_HOST/webhooks/vapi", "credentialId": "YOUR_CUSTOM_CREDENTIAL_ID",
          "timeoutSeconds": 55, "backoffPlan": {"type": "exponential", "maxRetries": 2,
          "baseDelaySeconds": 1, "excludedStatusCodes": [400, 401, 403, 404, 413, 415]}}

PROGRESS = {
    "nivaran_start": ("I'll help you report this.", "जी, आपकी शिकायत लिख लेता हूँ।", "हो, तुमची तक्रार लिहून घेतो."),
    "nivaran_reply": ("Got it.", "जी।", "ठीक आहे."),
    "nivaran_edit": ("I'll update that detail.", "ठीक है, ये जानकारी बदल देता हूँ।", "ठीक आहे, ही माहिती बदलतो."),
    "nivaran_review": ("Let me read that back.", "एक बार जानकारी दोहरा देता हूँ।", "एकदा माहिती पुन्हा सांगतो."),
    "nivaran_confirm": ("I'll submit it now.", "ठीक है, शिकायत दर्ज करता हूँ।", "ठीक आहे, तक्रार नोंदवतो."),
}


def inline(schema, defs):
    if isinstance(schema, list):
        return [inline(item, defs) for item in schema]
    if not isinstance(schema, dict):
        return schema
    if "$ref" in schema:
        return inline(defs[schema["$ref"].split("/")[-1]], defs)
    if "anyOf" in schema:
        # Vapi's Function editor requires primitive property types. Optional values
        # are omitted by the model, not sent as JSON null. Backend accepts omission.
        variants = [item for item in schema["anyOf"] if item.get("type") != "null"]
        if len(variants) != 1:
            raise ValueError("Unsupported Vapi property union")
        return inline(variants[0], defs)
    # Dashboard's publish validator accepts a smaller dialect than JSON Schema.
    # Enforce lengths/defaults/extra-field rejection on the server, not in the tool editor.
    allowed = {"type", "properties", "required", "description", "enum", "items", "additionalProperties"}
    return {key: ({name: inline(prop, defs) for name, prop in value.items()}
                  if key == "properties" else inline(value, defs))
            for key, value in schema.items() if key in allowed}


def templates():
    tools = []
    for name, model in TOOLS.items():
        schema = model.model_json_schema()
        schema.setdefault("required", [])
        tools.append({"type": "function", "async": False,
                      "function": {"name": name, "description": DESCRIPTIONS[name],
                                   "parameters": inline(schema, schema.get("$defs", {}))},
                      "server": SERVER,
                      "messages": [{"type": "request-start", "blocking": False,
                                    "contents": [
                                        {"type": "text", "language": language, "text": text}
                                        for language, text in zip(("en", "hi", "mr"), PROGRESS[name])
                                    ]}]})
    assistant = {
        "name": "Nivaran AI inbound intake",
        "firstMessage": "नमस्ते! मैं निवारण का AI सहायक हूँ। नांदेड़ में किस समस्या की शिकायत करनी है?",
        "firstMessageMode": "assistant-speaks-first",
        "voice": {"provider": "vapi", "voiceId": "Sagar", "version": "2", "language": "auto", "speed": 1},
        "transcriber": {"provider": "deepgram", "model": "flux-general-multi-v1.5", "languages": ["en", "hi", "mr"], "endpointing": 300, "confidenceThreshold": 0.4, "eotThreshold": 0.7, "eotTimeoutMs": 2000, "numerals": False},
        "server": {**SERVER, "timeoutSeconds": 45}, "serverMessages": ["tool-calls", "transcript", "status-update"],
        "artifactPlan": {"recordingEnabled": False, "videoRecordingEnabled": False,
                         "loggingEnabled": False, "pcapEnabled": False, "transcriptPlan": {"enabled": False}},
        "model": {"messages": [{"role": "system", "content": (HERE / "SYSTEM_PROMPT.md").read_text()}],
                  "toolIds": [f"YOUR_{name.upper()}_TOOL_ID" for name in TOOLS]},
    }
    return tools, assistant


if __name__ == "__main__":
    for name, value in zip(("tools.example.json", "assistant.patch.example.json"), templates()):
        (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
