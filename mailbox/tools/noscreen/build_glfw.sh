# Builds libglfw_noscreen.so from the official source. Same input, same output: two builds in two folders gave the same SHA-256.
# usage: bash build_glfw.sh <empty folder>      needs git, cmake, gcc (pip install cmake ninja works too)
set -euo pipefail; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; cd "$1"
git clone -q https://github.com/glfw/glfw src; cd src; git checkout -q 92dcf4ce74f2e2554a98fea09be7c705c17daa5a
git apply "$here/glfw_noscreen.patch"
cmake -S . -B b -DBUILD_SHARED_LIBS=ON -DGLFW_BUILD_X11=OFF -DGLFW_BUILD_WAYLAND=OFF -DGLFW_BUILD_EXAMPLES=OFF -DGLFW_BUILD_TESTS=OFF -DGLFW_BUILD_DOCS=OFF -DCMAKE_BUILD_TYPE=Release > /dev/null
cmake --build b -j2 > /dev/null; f=$(readlink -f b/src/libglfw.so); sha256sum "$f" "$here/libglfw_noscreen.so"
echo "made with gcc 13.3.0 (Ubuntu 24.04). Another compiler gives another hash, then use your own file: cp $f $here/libglfw_noscreen.so"
