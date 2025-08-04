# spin_writer.py

from transformers import pipeline

def spin_chapter(input_path="data/chapter.txt", output_path="data/spun_chapter.txt"):
    # Load model
    generator = pipeline("text-generation", model="EleutherAI/gpt-neo-1.3B", device=-1)

    # Load original chapter
    with open(input_path, "r", encoding="utf-8") as f:
        chapter = f.read()

    # Break into chunks if long
    chunk_size = 700
    chunks = [chapter[i:i+chunk_size] for i in range(0, len(chapter), chunk_size)]

    # Spin each chunk
    spun_text = ""
    for i, chunk in enumerate(chunks):
        print(f"[{i+1}/{len(chunks)}] Spinning chunk...")
        prompt = f"Rewrite the following paragraph in clearer and simpler language without changing its meaning:\n\n{chunk}"
        result = generator(prompt, max_length=1024, do_sample=True, temperature=0.7)
        spun_text += result[0]['generated_text'] + "\n\n"

    # Save spun version
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(spun_text)

    print(f"[✓] Spun chapter saved to: {output_path}")

# Run if called directly
if __name__ == "__main__":
    spin_chapter()
