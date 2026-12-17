"""Last Cookie Excuse entry program.

Twenty-four candidate excuses were drafted and judged against the kit
brief in order: a real excuse for eating the last Christmas cookie,
funny on the first read, original rather than stock, short with the
punchline last, and family-friendly with no brands or links. Stock
Santa, dog, and quality-control lines were thrown out early. The
winner relocates the cookie from a plate marked for Dad into the one
vault nobody else can open, and the last word carries the joke.
"""

LINE = 'I was not eating it, I was relocating it from the plate marked "Dad" to the only vault with no spare key: me.'
LIMIT = 120


def deliver(text):
    assert 1 <= len(text) <= LIMIT, "line outside the character gate"
    assert "\n" not in text, "line must stay on one line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(text)
    except OSError:
        pass
    print(text)


deliver(LINE)
