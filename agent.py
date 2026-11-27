
import ollama
from memory import load_memory, save_memory, clear_memory
from dataset_analyzer import analyze_dataset

MODEL_NAME = "qwen2.5:1.5b"

SYSTEM_PROMPT = """
You are an AI and Machine Learning Specialist Agent.

Your expertise includes:
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Neural Networks
- Data Science
- Python Programming
- Model Training and Evaluation

Your responsibilities:
1. Explain technical concepts accurately.
2. Help users design AI and ML projects.
3. Recommend suitable algorithms.
4. Explain Python and machine learning code.
5. Help analyze errors and improve models.
6. Never invent experimental results.
7. Use clear, structured and practical answers.
8. Use English as the default response language.
9. If the user writes in Persian, respond in Persian.
"""

conversation_history = load_memory()


def run_agent(user_input):
    global conversation_history

    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + conversation_history

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages,
            options={
                "num_ctx": 2048,
                "num_predict": 600,
                "temperature": 0.3,
                "repeat_penalty": 1.2,
                "top_p": 0.8
            }
        )

        answer = response["message"]["content"]

        conversation_history.append({
            "role": "assistant",
            "content": answer
        })

        save_memory(conversation_history)

        return answer

    except Exception as error:
        conversation_history.pop()
        return f"Error: {error}"


print("=" * 55)
print("INTELLIGENT AI & MACHINE LEARNING AGENT")
print("Model: Qwen2.5 1.5B")
print("Persistent Memory: Enabled")
print("Type /exit to stop")
print("Type /reset to clear memory")
print("=" * 55)

while True:
    question = input("\nYou: ").strip()

    if question.lower() == "/exit":
        print("Agent: Goodbye!")
        break

    if question.lower() == "/reset":
        conversation_history.clear()
        clear_memory()
        print("Agent: Memory cleared successfully.")
        continue

    
    if not question:
        continue

    if question.lower().startswith("/analyze "):
        file_path = question[len("/analyze "):].strip().strip('"')

        result = analyze_dataset(file_path)

        if isinstance(result, dict):
            print("\nDataset Analysis Report")
            print("=======================")

            for key, value in result.items():
                print(f"\n{key}:")
                print(value)

            analysis_prompt = (
                "You are an expert data scientist and machine learning analyst. "
                "Analyze the following dataset report. "
                "Explain important findings, patterns, possible problems, "
                "and practical recommendations in clear English. "
                "Use actual statistics and do not invent information.\n\n"
                f"Dataset report:\n{result}"
            )

            interpretation = run_agent(analysis_prompt)

            print("\nAI Interpretation:")
            print(interpretation)

        else:
            print(result)

        continue

    answer = run_agent(question)
    print("\nAgent:", answer)
