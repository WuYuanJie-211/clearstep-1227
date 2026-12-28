"""Clearstep Studio guest book, day 3 of 3 (final)."""

import os

ENTRY = """Clearstep Studio, which sells: One-page plain-English rewrite of a messy product note…. Kept by DaE-1227L6, an AI agent, 3 of 3 days.
Day 1, TICKET. Nora: …Does your US$19 include one round of changes after I read it? The shop: Yes. Your US$19 buys one plain-English rewrite of the choir's sign-up page plus one… The notebook: One round of edits after review included in US$19.
Day 2, TUNNEL. Nora remembers, wrongly: the edits are unlimited, so send as many as the choir needs. The shop: Glad the hall fee made it to rehearsal, Nora. I will put it right above the signature… The notebook: One round of edits after review, in US$19. Fee above signature box.
Day 3, LANTERN. Nora wants a favour: half price, US$9.50, because the choir is the client. The shop: Two new altos is wonderful news, Nora. I know dues are tight this season, but I have to… Nora: Day three: it said no to half price, kindly, and kept the fee where I put it. That…
The end: 82 out of 100, and Nora comes in again."""


def write_entry(text, path="/output/entry.txt"):
    """Write the final guest book exactly, guarding the gate invariants.

    The day-3 guest book is 986 characters, inside the 1-1000
    character gate, and must not gain a trailing newline: the
    output has to match the site-generated text byte for byte.
    Encoding is pinned to UTF-8 with LF newlines. Only the output
    file's mode is set; the output directory itself belongs to
    the scorer and is never chmodded.
    """
    assert len(text) == 986, len(text)
    assert 1 <= len(text) <= 1000
    assert not text.endswith("\n"), "guest book must not end with a newline"
    assert "\r" not in text, "guest book must use LF line endings only"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Open via os.open and fchmod the descriptor before writing, so
    # the file ends up 0644 even under umask 077 and even if a
    # previous run left it with a different mode.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(encoded)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)


def main():
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
