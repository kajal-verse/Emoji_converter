import argparse

# Emoji dictionary
emoji_dict = {
    "happy": "😊",
    "sad": "😢",
    "love": "❤️",
    "angry": "😠",
    "cool": "😎",
    "laugh": "😂"
}

def convert_text(text):
    words = text.split()
    return " ".join([emoji_dict.get(word.lower(), word) for word in words])

def main():
    parser = argparse.ArgumentParser(description="Convert text into emojis")
    parser.add_argument("--text", type=str, help="Input text")

    args = parser.parse_args()

    # If text argument is given, use it
    if args.text:
        text = args.text
    else:
        # Otherwise ask user for input
        text = input("Enter your text: ")

    result = convert_text(text)

    print("\nConverted Text:")
    print(result)

if __name__ == "__main__":
    main()