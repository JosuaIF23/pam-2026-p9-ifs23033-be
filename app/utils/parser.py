import json
import re

def parse_llm_response(result):
    try:
        content = result.get("response") or result

        # 🔥 hapus ```json ... ```
        content = re.sub(r"```json\n|\n```", "", content)

        parsed = json.loads(content)

        # Ubah keys pencarian dari motivations ke recommendations
        return parsed.get("recommendations", [])

    except Exception as e:
        raise Exception(f"Invalid JSON from LLM: {str(e)}")