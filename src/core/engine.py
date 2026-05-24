"""StudyBuddyEngine — Core AI engine for study assistance."""
import os
import json
import aiohttp


class StudyBuddyEngine:
    """AI-powered study buddy using MiMo V2.5 for step-by-step explanations."""

    SYSTEM_PROMPT = """You are an expert AI Study Buddy. You help students understand exam questions by:
1. Analyzing the question to identify key concepts
2. Providing step-by-step solutions with clear explanations
3. Mapping related concepts students should know
4. Suggesting study plans and practice problems

Always respond in structured JSON with these fields:
- question_analysis: {type, difficulty, topics, key_concepts}
- step_by_step: [{step, explanation, formula_if_any}]
- concept_map: [{concept, relation, importance}]
- study_plan: [{topic, priority, estimated_time, resources}]
- practice_problems: [{problem, hint, solution_preview}]

Be encouraging and thorough. Use markdown for formulas."""

    def __init__(self, api_key: str = None, api_url: str = None, model: str = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "demo_key")
        self.api_url = api_url or os.getenv("MIMO_API_URL", "https://api.xiaomi.com/v1/chat/completions")
        self.model = model or os.getenv("MIMO_MODEL", "MiMo-V2.5")

    async def process(self, question: str, subject: str = "General",
                      context: str = "") -> dict:
        """Process a study question and return comprehensive analysis."""
        user_msg = f"Subject: {subject}\n\nQuestion: {question}"
        if context:
            user_msg += f"\n\nAdditional Context: {context}"

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": user_msg}
            ],
            "temperature": 0.7,
            "max_tokens": 2000
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url,
                    json=payload,
                    headers={"Authorization": f"Bearer {self.api_key}",
                             "Content-Type": "application/json"},
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as resp:
                    data = await resp.json()
                    content = data["choices"][0]["message"]["content"]
                    try:
                        return json.loads(content)
                    except json.JSONDecodeError:
                        return {"raw_response": content, "status": "parsed_text"}
        except Exception as e:
            return {"error": str(e), "status": "failed"}

    async def get_concept_explanation(self, concept: str) -> dict:
        """Get a detailed explanation of a specific concept."""
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "Explain academic concepts in detail with examples."},
                {"role": "user", "content": f"Explain in detail: {concept}"}
            ],
            "temperature": 0.5,
            "max_tokens": 1500
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url, json=payload,
                    headers={"Authorization": f"Bearer {self.api_key}",
                             "Content-Type": "application/json"},
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as resp:
                    data = await resp.json()
                    return {"concept": concept,
                            "explanation": data["choices"][0]["message"]["content"]}
        except Exception as e:
            return {"error": str(e)}

    async def generate_practice(self, topic: str, count: int = 3) -> dict:
        """Generate practice problems on a topic."""
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system",
                 "content": "Generate practice problems with solutions in JSON format: "
                            "[{problem, difficulty, hint, solution}]"},
                {"role": "user",
                 "content": f"Generate {count} practice problems on: {topic}"}
            ],
            "temperature": 0.8,
            "max_tokens": 2000
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url, json=payload,
                    headers={"Authorization": f"Bearer {self.api_key}",
                             "Content-Type": "application/json"},
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as resp:
                    data = await resp.json()
                    content = data["choices"][0]["message"]["content"]
                    try:
                        return {"problems": json.loads(content), "topic": topic}
                    except json.JSONDecodeError:
                        return {"raw": content, "topic": topic}
        except Exception as e:
            return {"error": str(e)}
