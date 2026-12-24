# Inventory tag relay

Call relay.transfer(rows, target) with a list of UTF-8 encodable strings and a target of "L" or "N". Each call gets a fresh empty reader. Preserve the input. Process every row in order, even after running out of room.

Each source row begins with a version and a vertical bar. Interpret the entire text before the first bar (the whole row if absent) as the version. Check these errors in order, reporting just the first per row.

1. "version" for anything other than uppercase L or N.
2. "frame" for missing separator, empty body or any extra raw vertical bar.
3. "escape" for any invalid N escape. In N, each % starts exactly %25 (percent) or %7C (vertical bar), case sensitive. Decode once. In L, % is ordinary and + means space. In N, + is ordinary. Both allow literal spaces. All other characters, including whitespace and Unicode, survive unchanged.
4. "unsupported" when targeting L with a decoded plus or vertical bar. L writes every space as +. N writes every percent and vertical bar using the N escapes. Apply these rules even for same-version transfers.
5. "wide" if the target body exceeds the tag limit in UTF-8 bytes. Ignore version and separator in all accounting.
6. "repeat" if the exact decoded name was already sent during this call.
7. "full" if the target body would exceed remaining reader capacity.

The tag limit is 12 bytes. The reader starts with twice the tag limit. Only sent tags consume capacity or reserve names. Exact fits succeed.

Return a dict with these keys in any order.

- sent is the list of complete canonical target rows in acceptance order.
- retry is the list of (zero-based input index, error string, original source string) tuples in rejection order, including every occurrence. The owner replays these strings on another reader.
- left is the remaining byte count.
- ready is a boolean indicating enough remaining room for one maximum-size tag.
