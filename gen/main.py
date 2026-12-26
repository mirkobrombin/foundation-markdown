# Writes the examples in testdata.
# usage: python3 gen/main.py spec.json gfm.txt extensions.txt
#   spec.json from spec.commonmark.org, the others from the tests of cmark-gfm
import json
import re
import sys

# Both files show a tab as this sign.
TAB = "\u2192"


def write(path, examples):
    with open(path, "w") as out:
        for name, text, html in examples:
            out.write(">>>> %s\n%s@@@@\n%s" % (name, text, html))


def examples(path, kinds):
    text = open(path).read().replace(TAB, "\t")
    fence = "`" * 32
    found = re.findall(
        r"^%s example ?(.*?)\n(.*?)^\.\n(.*?)^%s$" % (fence, fence),
        text,
        re.M | re.S,
    )
    out = []
    for number, (kind, source, html) in enumerate(found, 1):
        if "<IGNORE>" in html:
            continue
        if kinds is None or kind.strip() in kinds:
            out.append((("%d %s" % (number, kind)).strip(), source, html))
    return out


def main():
    spec = json.load(open(sys.argv[1]))
    write(
        "testdata/commonmark.txt",
        [(one["example"], one["markdown"], one["html"]) for one in spec],
    )
    kinds = ["autolink", "table", "strikethrough", "tagfilter"]
    write(
        "testdata/github.txt",
        examples(sys.argv[2], kinds) + examples(sys.argv[3], None),
    )


main()
