# Case #04 — Official solution

`Path` has no `read_content()` method. Use `config.read_text()` to read text. A compile step cannot tell whether that attribute lookup will succeed. Test by running the code against a known input file and asserting the returned content.

[Back to the case](README.md) · [Evidence](README.md#evidence)
