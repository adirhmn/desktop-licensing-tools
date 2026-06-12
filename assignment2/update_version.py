import os
import re
import sys


def update_file(filepath, pattern, replacement):
    if not os.path.isfile(filepath):
        print(f"Error: {filepath} not found", file=sys.stderr)
        return False

    try:
        os.chmod(filepath, 0o755)
    except OSError:
        pass  # might not have permission, but try to continue

    tmp = filepath + ".tmp"
    with open(filepath, 'r') as f:
        content = f.read()

    new_content = re.sub(pattern, replacement, content)

    with open(tmp, 'w') as f:
        f.write(new_content)

    os.replace(tmp, filepath)
    print(f"Updated {filepath}")
    return True


def main():
    source_path = os.environ.get("SourcePath")
    build_num = os.environ.get("BuildNum")

    if not source_path or not build_num:
        print("Error: SourcePath and BuildNum environment variables must be set", file=sys.stderr)
        sys.exit(1)

    base_dir = os.path.join(source_path, "develop", "global", "src")

    update_file(
        os.path.join(base_dir, "SConstruct"),
        r"point\s*=\s*\d+",
        f"point={build_num}"
    )

    update_file(
        os.path.join(base_dir, "VERSION"),
        r"ADLMSDK_VERSION_POINT\s*=\s*\d+",
        f"ADLMSDK_VERSION_POINT={build_num}"
    )


if __name__ == "__main__":
    main()
