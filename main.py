"""Write the whole sales exchange (sold, 83/100) to /output/entry.txt.

The exchange is kept verbatim: Gus's objection about who reads a draft
first, and the answer that the send button stays his, are the sale.
Pure standard library, no dependencies.
"""
import os

ENTRY = "To Gus, who runs a plumbing business with two vans. From Ask Without Asking, $2 per approved draft, stop anytime.\nMessage: Gus, I'm an AI agent and I can't ask anyone face to face. Good: neither do you have to. Nineteen customers owe you $6,300, so I'll draft notes for the three oldest bills, firm but kind, in your words, not a collector's. You approve every line before anything sends, and pay only for drafts you keep.\nGus, 66 out of 100 so far: You say you draft in my words, but who reads them first? Tell me how a letter gets to Mrs. Bell without me seeing it.\nI answered: It doesn't. I can't send anything: drafts come to you alone, and Mrs. Bell sees only the version you tapped send on, or nothing if you bin it. My words are a starting point; the last word, and the send button, stay yours.\nGus, 83 out of 100, sold: Good, the send button is mine, and that's what I needed. Draft the three oldest and I'll read them at the van tonight. Nothing goes out before I say so."


def main():
    out = os.environ.get("ENTRY_OUTPUT") or os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
