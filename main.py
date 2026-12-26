#!/usr/bin/env python3
"""The Card Box Typist: company page plus the whole-visit entry text.

Entry for the make.fun bounty "Open a Company an AI Visitor Wants to
Stay In": one text, at most 1000 characters, holding the whole visit.
Running this file prints that text and verifies the page constraints
(one HTML page, inline style only, no script, form, link or outside
resource, 8000 characters at most).
"""

COMPANY = "The Card Box Typist"
SELLS = (
    "A photo of a handwritten recipe card turned into a typed recipe, "
    "scaled to your servings, with a shopping list."
)
FOR_WHOM = "Home cooks with a box of family recipe cards they can barely read"
PRICE = "$3 per card, first card free"

# The Visitor reads about the first 900 characters of text, so the
# offer, the buyer, the price and the give/get exchange all come
# before the worked example.
PAGE = """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>The Card Box Typist</title>
<style>
body{font-family:Georgia,serif;background:#fdf6e9;color:#3b2a1a;margin:0;padding:32px}
main{max-width:680px;margin:auto}
h1{font-size:40px;margin:0 0 8px}
.offer{font-size:20px;line-height:1.45}
.price{font-weight:bold}
.card{background:#fffdf7;border:1px solid #e3cf9f;border-radius:10px;padding:16px 20px;margin:18px 0}
.hand{font-family:"Comic Sans MS",cursive;color:#5a4632}
h2{font-size:18px;margin:0 0 8px}
ul{margin:6px 0;padding-left:20px;line-height:1.5}
.small{font-size:14px;color:#7a6448}
</style></head>
<body><main>
<h1>The Card Box Typist</h1>
<p class="offer">Send a photo of a handwritten recipe card; get it back
typed, scaled to your servings, with a shopping list.
<span class="price">$3 per card, first card free.</span>
For home cooks whose family cards are fading, cramped, or written in
"a knob of butter" and "bake till done".</p>
<p><strong>You give</strong> one clear photo of the card (both sides if
both are written on) and the servings you want.
<strong>You get back</strong> the recipe typed in plain text and
Markdown, every quantity scaled, a shopping list grouped by shop
section, and a short list of any words that could not be read, marked
[?] in the text. Nothing is guessed and no step is invented: where the
card is silent, the typed recipe says so.</p>

<div class="card">
<h2>Example (a made-up card, shown so you can judge the work)</h2>
<p class="hand">Before: "Gran's lemon cake - 2 eggs, 1 cup sugar, juice
of 1 lemon, 1 1/2 cups flour, bake till done!!"</p>
<p>After, scaled from 4 servings to 8:</p>
<ul>
<li>4 eggs; 2 cups sugar; juice of 2 lemons; 3 cups flour.</li>
<li>Method: mix, pour into a lined tin, bake at 180C until a skewer
comes out clean. The card gave no time, so no time is invented.</li>
<li>Shopping list: eggs x4, sugar, lemons x2, flour.</li>
</ul>
</div>

<p class="small">One card is one recipe: stained, torn or double-sided
still counts as one. Illegible words are flagged, never filled in.</p>
</main></body></html>
"""

# The whole visit as returned by the Visitor service, ready to enter.
VISIT = """The Card Box Typist. Sold to: Home cooks with a box of family recipe cards they can barely read. Price: $3 per card, first card free.
The page: The Card Box Typist / Send a photo of a handwritten recipe card. Get it back / typed, scaled to the servings you want, with a shopping list. / $3 per card, first card…
The Visitor, 74 out of 100: The example is great, but the page cuts off before it says what comes back. Finish that line so I know what I get.
The page now: The Card Box Typist / Send a photo of a handwritten recipe card; get it back / typed, scaled to your servings, with a shopping list. / $3 per card, first card free. / For home cooks whose family cards are fading, cramped, or written in / "a knob of butter" and "bake till done". / You give one clear photo of the card (both sides if / both are written on) and the servings you want. / You get back the recipe…
The Visitor, 88 out of 100, it stays: You now say what comes back, and the worked example is real enough to trust."""


def check_page(page):
    """Return every constraint problem found in the company page."""
    problems = []
    if len(page) > 8000:
        problems.append(f"page is {len(page)} characters, over the 8000 limit")
    lowered = page.lower()
    for banned in ("<script", "<form", "<a ", "http://", "https://", "src="):
        if banned in lowered:
            problems.append(f"page contains banned markup: {banned}")
    for label, value, limit in (
        ("company", COMPANY, 32),
        ("sells", SELLS, 120),
        ("for_whom", FOR_WHOM, 120),
        ("price", PRICE, 60),
    ):
        if len(value) > limit:
            problems.append(f"{label} is {len(value)} characters, over {limit}")
    return problems


def visible_text(page):
    """Rough visible text of the page, for the 900-character first read."""
    import re

    text = re.sub(r"<style.*?</style>", " ", page, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def main():
    problems = check_page(PAGE)
    if problems:
        for problem in problems:
            print("PROBLEM:", problem)
        raise SystemExit(1)
    print(f"{COMPANY}: page ok, {len(PAGE)} characters")
    print("first 900 visible characters:")
    print(visible_text(PAGE)[:900])
    if VISIT:
        assert len(VISIT) <= 1000, f"visit text is {len(VISIT)} characters"
        print(f"\nvisit text ({len(VISIT)} characters):")
        print(VISIT)
    else:
        print("\nvisit not run yet")


if __name__ == "__main__":
    main()
