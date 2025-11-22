from PIL import Image

def resize_image(input_path, output_path, new_width, new_height):
    try:
        img = Image.open(input_path)
        resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        resized.save(output_path)
        print(f"✅ Image resized and saved as: {output_path}")
    except FileNotFoundError:
        print("❌ Error: Input file not found. Check the path.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    print("\n=== 🖼️ Image Resizer Tool ===\n")

    input_path = input(" Enter input image path: ").strip()
    output_path = input(" Enter output save path (ex: output.jpg): ").strip()
    width = int(input(" Enter new width: "))
    height = int(input(" Enter new height: "))

    resize_image(input_path, output_path, width, height)
