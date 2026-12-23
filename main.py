"""make.fun entry: The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock."""

import os

ENTRY_TEXT = "Your navy crew sock is paying rent in my drainage pump for your crimes against liquid fabric softener."

def main():
    output_dir = "/output"
    fallback_path = "entry.txt"
    
    target_path = fallback_path
    try:
        os.makedirs(output_dir, exist_ok=True)
        test_path = os.path.join(output_dir, "test_write.tmp")
        with open(test_path, "w", encoding="utf-8") as f:
            f.write("test")
        os.remove(test_path)
        target_path = os.path.join(output_dir, "entry.txt")
    except (OSError, PermissionError):
        pass

    with open(target_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    print(f"Successfully wrote entry to {target_path}")

if __name__ == "__main__":
    main()
