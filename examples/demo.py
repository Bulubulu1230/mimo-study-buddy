"""Demo script for mimo-study-buddy."""
import asyncio
from src.core.engine import StudyBuddyEngine
from src.utils.helpers import extract_subject, format_steps


async def main():
    engine = StudyBuddyEngine(api_key="demo_key")

    # Example 1: Math question
    question = "Solve the quadratic equation x² - 5x + 6 = 0"
    subject = extract_subject(question)
    print(f"📚 Question: {question}")
    print(f"📖 Subject: {subject}")
    print("🔄 Processing...\n")

    result = await engine.process(question, subject)
    print("✅ Result:")
    print(result)

    # Example 2: Concept explanation
    print("\n---\n")
    concept_result = await engine.get_concept_explanation("Photosynthesis")
    print(f"💡 Concept: {concept_result}")

    # Example 3: Practice problems
    print("\n---\n")
    practice = await engine.generate_practice("Quadratic Equations", 2)
    print(f"🎯 Practice: {practice}")


if __name__ == "__main__":
    asyncio.run(main())
