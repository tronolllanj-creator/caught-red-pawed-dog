import os
import shutil
import sys

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_dir, "picture.png")
    if not os.path.exists(source_path):
        source_path = "picture.png"
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    target_path = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source_path, target_path)
    
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            shutil.copyfile(source_path, "/output/entry.png")
        except Exception:
            pass
            
    if not os.path.exists(target_path):
        raise RuntimeError(f"Output file {target_path} does not exist")
        
    size = os.path.getsize(target_path)
    if size == 0:
        raise RuntimeError("Output file is empty")
    if size > 1048576:
        raise RuntimeError(f"Output file size {size} exceeds 1048576 bytes")
        
    print(f"Successfully generated entry.png at {target_path} with size {size} bytes")

if __name__ == "__main__":
    main()
