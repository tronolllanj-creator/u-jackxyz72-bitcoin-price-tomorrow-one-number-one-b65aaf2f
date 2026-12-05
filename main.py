import os

"""
# Entry validated: output is 1-280 chars, one call, deterministic.
Entrypoint script that writes a specific financial market commentary string 
to the designated output directory and a secondary location.
"""

CALL = "$45,000 at the 7 December close: following the $3.79 billion liquidation flush to the $42,000 flash-crash low, cascading short-covering will trigger a rapid recovery toward the $45,500 December 4 close."

def main() -> None:
    content = CALL + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Content failed validation constraints.")
    
    # Determine primary output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output/entry.txt if out_dir is different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))

if __name__ == "__main__":
    main()
