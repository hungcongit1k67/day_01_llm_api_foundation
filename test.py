from template import call_openai

prompt = "Hãy kể cho tôi một sự thật thú vị về Việt Nam."
temperatures = [0.0, 0.5, 1.0, 1.5]

for temp in temperatures:
    response, latency = call_openai(
        prompt=prompt,
        temperature=temp,
        top_p=0.9,
        max_tokens=256,
    )
    print("=" * 60)
    print(f"Temperature: {temp}")
    print(f"Latency: {latency:.2f}s")
    print(response)
    print()