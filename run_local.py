from explainer import explain

if __name__ == "__main__":
    topic = input("Topic: ").strip()
    level = input("Level (beginner/intermediate/advanced): ").strip() or "beginner"

    result = explain(topic, level)

    print("\n--- RESPONSE ---\n")
    print(result["response"])

    if not result["valid"]:
        print("\n⚠️ Format issue detected")
        print("Missing sections:", result["missing_sections"])
