# Pixel Manipulation for Image Encryption

## Prodigy Infotech Internship - Task 02

This project is a simple image encryption and decryption tool developed using Python. It uses pixel manipulation and the XOR operation to encrypt and decrypt images.

## Features

* Encrypt images using pixel manipulation
* Decrypt encrypted images
* Uses XOR operation on RGB pixel values
* User-defined encryption key
* Simple command-line interface

## Technologies Used

* Python
* Pillow (PIL)
* XOR Bitwise Operation

## How It Works

An image is made up of pixels. Each pixel contains RGB values:

* Red
* Green
* Blue

The program applies the XOR operation to each RGB value using a key.

### Encryption

```text
Encrypted Pixel = Original Pixel XOR Key
```

### Decryption

The same key is used again:

```text
Original Pixel = Encrypted Pixel XOR Key
```

Because XOR has the property:

```text
A XOR B XOR B = A
```

the original image can be recovered using the same key.

## Installation

Install the required Pillow library:

```bash
pip install pillow
```

## How to Run

Run the Python program:

```bash
python image_encryption.py
```

The program will ask:

```text
Enter 1 to Encrypt or 2 to Decrypt:
```

### Encryption Example

Choose:

```text
1
```

Enter the image path:

```text
input/photo.jpg
```

Enter the output path:

```text
encrypted.png
```

Enter an encryption key between 0 and 255:

```text
123
```

The program will create the encrypted image.

### Decryption Example

Run the program again and choose:

```text
2
```

Input:

```text
encrypted.png
```

Output:

```text
decrypted.png
```

Use the same key:

```text
123
```

The decrypted image should match the original image.

## Project Structure

```text
PRODIGY_CS_02/
│
├── image_encryption.py
├── README.md
├── input/
│   └── photo.jpg
├── encrypted.png
└── decrypted.png
```

## Testing

The project was tested by:

1. Encrypting an original image.
2. Checking the encrypted image.
3. Decrypting the encrypted image.
4. Using the same encryption key.
5. Comparing the decrypted image with the original image.

## Limitations

This is an educational project demonstrating basic pixel manipulation and XOR-based encryption. It is not intended to provide strong security for sensitive or confidential images.

## Learning Outcomes

Through this project, I learned:

* Python image processing
* Working with RGB pixels
* File handling
* Bitwise XOR operations
* Basic encryption and decryption concepts
* Error handling

## Internship

**Prodigy Infotech Internship - Task 02**

### Author

Chandana
V