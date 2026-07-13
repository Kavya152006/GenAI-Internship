from models.image_generator import generate_image

print("=" * 50)
print("Image Generation Test")
print("=" * 50)

prompt = input("Enter image prompt: ")

try:
    image_path = generate_image(prompt)
    print(f"\n✅ Image saved at: {image_path}")

except Exception as e:
    print(f"\n❌ Error: {e}")