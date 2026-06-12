import os
import shutil
import update_version

# Setup test files
src_dir = os.path.join("develop", "global", "src")
os.makedirs(src_dir, exist_ok=True)

with open(os.path.join(src_dir, "SConstruct"), "w") as f:
    f.write("config.version = Version(point=6,)\n")

with open(os.path.join(src_dir, "VERSION"), "w") as f:
    f.write("ADLMSDK_VERSION_POINT=6\n")

os.environ["SourcePath"] = os.getcwd()
os.environ["BuildNum"] = "99"

update_version.main()

# Check results
with open(os.path.join(src_dir, "SConstruct")) as f:
    assert "point=99" in f.read(), "SConstruct update failed"

with open(os.path.join(src_dir, "VERSION")) as f:
    assert "ADLMSDK_VERSION_POINT=99" in f.read(), "VERSION update failed"

shutil.rmtree("develop")
print("All tests passed.")
