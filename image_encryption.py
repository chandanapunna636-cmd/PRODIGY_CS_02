from PIL import Image


def encrypt_image(input_path, output_path, key):
    image = Image.open(input_path).convert("RGB")
    pixels = image.load()

    for y in range(image.height):
        for x in range(image.width):
            r, g, b = pixels[x, y]

            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    image.save(output_path)
    print("Image encrypted successfully!")


def decrypt_image(input_path, output_path, key):
    image = Image.open(input_path).convert("RGB")
    pixels = image.load()

    for y in range(image.height):
        for x in range(image.width):
            r, g, b = pixels[x, y]

            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    image.save(output_path)
    print("Image decrypted successfully!")


print("PIXEL IMAGE ENCRYPTION TOOL")
print("----------------------------")

choice = input("Enter 1 to Encrypt or 2 to Decrypt: ")

input_path = input("Enter image path: ")
output_path = input("Enter output image path: ")
key = int(input("Enter key (0-255): "))

if choice == "1":
    encrypt_image(input_path, output_path, key)

elif choice == "2":
    decrypt_image(input_path, output_path, key)

else:
    print("Invalid choice!")