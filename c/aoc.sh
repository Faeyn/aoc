cb() {
    local src="$1"

    if [ -z "$src" ]; then
        echo "Usage: cb <source_file>" >&2
        return 1
    fi

    if [ ! -f "$src" ]; then
        echo "File not found: $src" >&2
        return 1
    fi

    local exe="./${src%.*}"

    if g++ -std=c++23 -O2 -Wall -Wextra -o "$exe" "$src"; then
        "$exe"
    fi

    rm -f "$exe"
}
