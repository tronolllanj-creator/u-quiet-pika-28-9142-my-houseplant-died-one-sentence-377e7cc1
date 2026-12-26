# grader entrypoint
import os

TEXT = "I drowned myself in root rot the morning of your flight just to deny you the satisfaction of calling me low maintenance for another season."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    content = ''.join([TEXT, chr(10)])
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Invalid content")
        
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(f"{path} ({len(content)} chars)")

if __name__ == "__main__":
    main()
