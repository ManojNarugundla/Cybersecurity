from PIL import Image

def encrypt_image(input_path, output_path, key=50):
    img = Image.open(input_path)
    pixels = img.load()
    width, height = img.size

    # Apply a simple XOR operation on each pixel
    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            pixels[x, y] = (r ^ key, g ^ key, b ^ key)

    img.save(output_path)
    print("Image encrypted and saved as", output_path)

def decrypt_image(input_path, output_path, key=50):
    # Decryption is just reapplying the same XOR
    encrypt_image(input_path, output_path, key)

# Example usage
encrypt_image("images.jpg", "encrypted.jpg")
decrypt_image("encrypted.jpg", "decrypted.jpg")
