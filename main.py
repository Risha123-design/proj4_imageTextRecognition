from image_processor import extract_text

print("=" * 60)
print("AI IMAGE TEXT RECOGNITION SYSTEM")
print("=" * 60)

image_path = input(
    "\nEnter image filename: "
)

try:

    detected_text = extract_text(image_path)

    print("\nDetected Text")
    print("-" * 40)

    if detected_text.strip():
        print(detected_text)
    else:
        print("No text detected.")

except Exception as e:
    print(f"\nError: {e}")