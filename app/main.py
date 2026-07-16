from app.summarizer import summarize_text

text = input("Enter text:\n\n").strip()

if not text:
    print("Please enter some text.")
else:
    print("\nSummary:\n")
    print(summarize_text(text))