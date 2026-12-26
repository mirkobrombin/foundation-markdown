# markdown

Reads Markdown and writes HTML for Foundation programs.

- `ToHtml` turns a text into a page with the rules of GitHub: tables, tasks, footnotes, words that are struck out and addresses that
  become links on their own. HTML within the text is left out and so are addresses that run programs, so that texts of strangers
  are safe.
- `Parse` reads a text into a `Document`, a tree of nodes. `Each` visits them all, `First`, `Next` and `Parent` go from one to
  another, and `Kind`, `Text`, `Address`, `Title`, `Level`, `Language`, `IsDone`, `Side` and `Line` tell what they are.
- `Words` returns the text within a node without any signs, for a search or a table of contents.
- `SetText`, `SetAddress` and `Remove` change a document before `Html` writes it, or `HtmlOf` a part of it.
- `Rules` choose what counts. `Plain` has the rules of CommonMark and `GitHub` those of GitHub. With `HasNames` headings get names
  that links can lead to, and with `KeepsHtml` a text that you trust keeps its HTML.
- `Address` and `NameOf` write an address and the name of a heading as a page needs them.

Every text is Markdown, so reading never fails. How long it takes grows with the size of the text, also for texts made to be slow.
Blocks within each other count up to a depth of 200.

## Use

```
dependency markdown ^0.1.0 registry foundation
```

```foundation
import markdown

fn main() i32 {
    print(markdown.ToHtml("# Hello\n\nThis is **good**.\n"))
    const text = "# One\n\nWords with a [link](https://example.com).\n\n## Two\n"
    const document = markdown.Parse(text, markdown.GitHub())
    document.Each(
        document.Root(),
        fn(node u64, isStart bool) void capture(document) {
            if isStart && document.Kind(node) == .Heading {
                print(document.Words(node))
            }
            if isStart && document.Kind(node) == .Link {
                print(document.Address(node))
            }
        }
    )
    0
}
```

The tests read all 652 examples of CommonMark 0.31.2 and those of `cmark-gfm` for what GitHub adds. `gen/main.py` writes them to
`testdata`. The examples of CommonMark are by John MacFarlane, under the Creative Commons license CC-BY-SA 4.0. Thousands of random
texts were compared with what `cmark` and `cmark-gfm` make of them. Where those two do not agree on how `~` works next to `*`,
this package follows `cmark`.

## License

MIT OR Apache-2.0. The examples of CommonMark in `testdata` keep their own license.
