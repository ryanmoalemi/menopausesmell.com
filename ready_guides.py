"""About, contact, and the two Ready guides approved on December 1, 2026.

CeraVe Hydrating Body Wash (B017610BG8) is omitted: Amazon showed it unavailable.
Draft 03 is not published. Product photos already on this site are reused.
Marketplace images are not copied here, and the author byline has no portrait.
"""
import html
import json

E = html.escape
TAG = 'menopausewash-20'
DISCLOSURE = (
    '<p class="disclosure">We may earn a commission from qualifying purchases. '
    'As an Amazon Associate I earn from qualifying purchases.</p>'
)
AUTHOR = 'By <a href="/about/">Ryan Moalemi</a>'


def store_button(asin):
    url = f'https://www.amazon.com/dp/{asin}?tag={TAG}'
    return (
        f'<a class="btn amazon" href="{E(url, quote=True)}" '
        'target="_blank" rel="noopener sponsored">Check price on Amazon</a>'
    )


def card(anchor, name, line, asin, image=None, more=None, more_label=None):
    photo = ''
    title = E(name)
    if more:
        title = f'<a href="{more}">{title}</a>'
    if image:
        alt = E(name, quote=True)
        img = f'<img src="/assets/{image}" alt="{alt}" width="140" height="170" loading="lazy">'
        photo = f'<a href="{more}">{img}</a>' if more else img
    detail = ''
    if more and more_label:
        detail = f'<a href="{more}">{E(more_label)}</a>'
    note = (
        'Photo already published on this site for this product. Marketplace images are not copied here.'
        if image else
        'The current package photo stays on the retailer listing. Marketplace images are not copied here.'
    )
    return (
        f'<article class="solution-card" id="{E(anchor, quote=True)}">'
        f'<div class="solution-product">{photo}<div><h3>{title}</h3><p>{E(line)}</p></div></div>'
        f'<div class="solution-actions">{store_button(asin)}{detail}</div>'
        f'<p class="note-small">{note}</p></article>'
    )


def table(headers, rows):
    head = ''.join(f'<th scope="col">{E(cell)}</th>' for cell in headers)
    body = ''
    for row in rows:
        body += '<tr>' + ''.join(f'<td>{E(cell)}</td>' for cell in row) + '</tr>'
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def quote(text, credit):
    return (
        f'<blockquote class="reader-quote"><p>{E(text)}</p></blockquote>'
        f'<span class="quote-credit">{E(credit)}</span>'
    )


def faq(items):
    blocks = ''.join(
        f'<details><summary>{E(question)}</summary><p>{answer}</p></details>'
        for question, answer in items
    )
    return f'<div class="faq" id="questions">{blocks}</div>'


def schema(graph):
    payload = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)
    return f'<script type="application/ld+json">{payload}</script>'


def article_page(eyebrow, h1, dek, jump_href, jump_label, body, graph):
    return (
        '<div class="wrap"><div class="breadcrumbs"><a href="/">Home</a> / '
        f'{E(eyebrow)}</div><header class="article-head">{DISCLOSURE}'
        f'<span class="eyebrow">{E(eyebrow)}</span><h1>{E(h1)}</h1>'
        f'<p class="dek">{E(dek)}</p><p class="byline">{AUTHOR} · Sources checked December 1, 2026</p>'
        f'<div class="actions"><a class="btn" href="{jump_href}">{E(jump_label)}</a></div></header>'
        f'<article class="article-body">{body}</article></div>{schema(graph)}'
    )


def itchy_body():
    washes = ''.join([
        card(
            'vanicream-gentle-body-wash',
            'Vanicream Gentle Body Wash',
            'No fragrance, no botanical extracts, no sulfates, glycerin second on the list. The simplest first swap if everything stings.',
            'B07FKQGN7F',
            image='vanicream.webp',
            more='/washes/vanicream-gentle-body-wash/',
            more_label='Full review on our Vanicream page',
        ),
        card(
            'vanicream-cleansing-bar',
            'Vanicream Cleansing Bar',
            'A soap-free syndet bar with petrolatum and no essential oils. For bar people whose skin reacted to Dove.',
            'B01N39E4LI',
        ),
        card(
            'dove-sensitive-skin-bar',
            'Dove Sensitive Skin Beauty Bar',
            'Fragrance-free and easy to find in multipacks. Some fragrance-free shoppers on Reddit say the reformulated bar smells and itches, so buy one bar before a multipack.',
            'B001ET7IQK',
        ),
        card(
            'avene-xeracalm-oil',
            'Avène XeraCalm A.D Lipid-Replenishing Cleansing Oil',
            'Fragrance-free oil that foams, with no sulfates, glycerin and jojoba oil. The splurge for very dry, itchy shins.',
            'B00EYOHGPU',
        ),
    ])
    compare = table(
        ['Check', 'Vanicream Gentle Body Wash', 'Vanicream Cleansing Bar', 'Dove Sensitive Skin Bar', 'Avène XeraCalm Oil'],
        [
            ['Format', 'Gel', 'Bar', 'Bar', 'Oil to foam'],
            ['Fragrance or essential oils in the list', 'None', 'None', 'None', 'None'],
            ['Sulfates (SLS/SLES)', 'No', 'No', 'No', 'No'],
            ['Leaves a moisturized feel', 'Light', 'Medium (petrolatum)', 'Medium', 'Rich'],
            ['Main cleanser', 'Coco-glucoside', 'Cocoyl isethionate', 'Lauroyl isethionate', 'Amphoacetate + glucosides'],
            ['Most common complaint', '"Slight smell" before rinsing', 'Few complaints found', 'Reformulation smell', 'Price'],
            ['Amazon rating (Dec 1, 2026)', '4.7 (14,045)', 'Check listing', 'Check listing', 'Check listing'],
        ],
    )
    contradictions = table(
        ['Product', 'What the label says', 'What the ingredient list shows'],
        [
            [
                'Aveeno Skin Relief Body Wash, 18 oz (Amazon ASIN B07JBNC2W8)',
                '"Fragrance-Free" in the title',
                'Coriander fruit oil, cardamom seed oil and myrrh oil, plus sodium laureth sulfate as the third ingredient. One reviewer: "I purchased this product because it claimed to be fragrance free. It is not."',
            ],
            [
                'Naturium The Glow Getter Multi-Oil Body Wash',
                '"Scent: Unscented"',
                'Vanilla, gardenia, clove flower, coconut, apricot and peach extracts. 702 reviewers mention its scent.',
            ],
            [
                'Bioderma Atoderm Shower Oil',
                'Made for "very dry to atopic skin"',
                'Fragrance (parfum), and "light fragrance" on the brand\'s own page',
            ],
        ],
    )
    questions = faq([
        (
            'Is a bar or a liquid better for menopausal dry skin?',
            'Format matters less than the first ingredient. A syndet bar (isethionate first) behaves much like a gentle liquid. A true soap bar is more drying.',
        ),
        (
            'Why do I itch more since perimenopause?',
            'Skin dryness and itch are commonly reported in perimenopause, and dry skin is more sensitive. The AAD\'s advice: if dryness continues after these steps, or the itch is widespread, keeps you awake or comes with a rash, see a board-certified dermatologist.',
        ),
        (
            'Does "dermatologist recommended" mean fragrance-free?',
            'No. Check the ingredient list for fragrance, parfum and plant oils every time you buy.',
        ),
    ])
    return f'''<h2>The 30-second answer</h2>
<ul>
<li>Pick a wash where the ingredient list, not the front label, shows no fragrance, no essential oils and no sodium laureth sulfate.</li>
<li>Keep showers to 5 to 10 minutes in warm water and put the wash only where you need it: underarms, groin, feet. That is the American Academy of Dermatology's advice, and it matches the most-upvoted Reddit tip we found (311 votes): "reducing water temperature made a big difference."</li>
<li>Moisturize while skin is still damp. If you never will, choose a wash with petrolatum or a glycerin-first formula so the shower does some of that work.</li>
</ul>
{quote('I have tried every kind of moisturizing body wash and end up itchy/burning/drier than I started.', 'r/WitchesVsPatriarchy, 358 upvotes')}
<h2 id="washes">The 4 washes worth trying</h2>
<div class="solution-grid">{washes}</div>
<h2>Side by side</h2>
{compare}
<h2>Labels that say one thing and list another</h2>
<p>We read the full ingredient lists on the live Amazon and brand pages on December 1, 2026. Three popular dry-skin products don't match their front labels:</p>
{contradictions}
<p>Aveeno Skin Relief has also been through repeated formula changes, according to r/SkincareAddiction ("new formula is horrible," 2023) and r/eczema ("Reformulated Again!!!," 2025). If an old favorite suddenly itches, compare the ingredient list on your new bottle with the one on your old bottle.</p>
<h2>Check the label for these words</h2>
<ul>
<li><strong>Plant oils with a smell:</strong> coriander, cardamom, myrrh, lavender, lavandin, grapefruit (Citrus Grandis), any "peel oil." If you avoid fragrance, avoid these too, even on a "fragrance-free" bottle.</li>
<li><strong>"Unscented":</strong> the AAD says unscented products can contain chemicals that hide the smell of other ingredients. Dermatologists recommend "fragrance-free" instead.</li>
<li><strong>Sodium laureth sulfate or sodium lauryl sulfate</strong> near the top: strong foamers that many dry-skin shoppers avoid.</li>
<li><strong>"Soap," "sodium tallowate," "sodium palmate"</strong> first on a bar: true soap, the usual cause of a tight, squeaky feeling. Syndet bars list an isethionate first.</li>
<li><strong>AHAs like mandelic, glycolic or lactic acid in a wash:</strong> useful for odor, but they can sting skin that is already itchy.</li>
</ul>
<h2>How to shower when your skin is this dry</h2>
<ol>
<li>Warm, not hot, for 5 to 10 minutes, with the bathroom door closed (AAD).</li>
<li>Use only enough wash to clean, without a thick lather, and only on underarms, groin and feet. Rinse everything else with water.</li>
<li>Pat dry. Leave skin a little damp.</li>
<li>Within a few minutes, put on a fragrance-free cream or ointment. AAD says creams and ointments work better than lotions.</li>
<li>Run a humidifier in the bedroom in winter.</li>
</ol>
{quote('I am definitely drier and itchier when I use regular body wash now.', 'r/Menopause, on switching to CeraVe Hydrating')}
<h2>Quick questions</h2>
{questions}
<p class="note-small">Sources: American Academy of Dermatology, "Dermatologists' top tips for relieving dry skin" (updated January 2, 2026); live Amazon and brand ingredient lists checked December 1, 2026. Reddit lines are personal reports from public threads, not clinical tests. General information, not medical advice. Itch that won't settle is worth showing to a board-certified dermatologist.</p>'''


def persimmon_body():
    washes = ''.join([
        card(
            'mirai-unscented-bar',
            'Mirai Clinical Deodorizing Persimmon Soap, Unscented',
            'Persimmon tannin and green tea catechins with no added fragrance. It is a true soap base, so keep it to the musty spots or it will dry you out.',
            'B0DP37D91R',
            image='mirai-unscented-soap.webp',
            more='/washes/mirai-unscented-bar/',
            more_label='Full review on our Mirai bar page',
        ),
        card(
            'mirai-persimmon-body-wash',
            'Mirai Clinical Purifying & Deodorizing Body Wash with Persimmon',
            'Persimmon ferment in a liquid you can mix with your usual wash. It lists grapefruit peel oil, lavandin and peppermint, so skip it if you need fragrance-free.',
            'B00UZX8V0S',
            image='mirai-at-sink.webp',
            more='/washes/mirai-persimmon-body-wash/',
            more_label='Full review on our Mirai wash page',
        ),
        card(
            'dove-sensitive-skin-bar',
            'Dove Sensitive Skin Beauty Bar',
            'For everywhere else. A fragrance-free isethionate bar that Dove says "doesn\'t dry skin like soap can," so the persimmon bar can stay on the musty spots.',
            'B001ET7IQK',
        ),
    ])
    smell = table(
        ['Check', 'Musty "nonenal" smell', 'Sharp sweat smell'],
        [
            ['Smells like', 'Stale, greasy, "musty vinegar"', 'Sour, oniony'],
            ['Where', 'Back of neck, behind ears, chest, upper back, pillowcase', 'Underarms, groin'],
            ['Shows up', 'Hours after washing, on fabric', 'Right after sweating or a hot flash'],
            ['Persimmon soap', 'The reason people buy it', 'Mixed results; antiperspirant does the sweat part'],
        ],
    )
    compare = table(
        ['Check', 'Mirai Unscented Bar', 'Mirai Body Wash', 'Pelican Kakishibu Family Soap', 'Dove Sensitive Skin Bar'],
        [
            ['Role', 'Musty hot spots', 'Musty hot spots, liquid', 'Japanese drugstore persimmon bar', 'Rest of body'],
            ['Persimmon listed', 'Persimmon tannin', 'Persimmon fruit juice ferment', 'Persimmon tannin', 'No'],
            ['Green tea listed', 'Yes', 'Yes', 'Tea leaf extract', 'No'],
            ['Fragrance or essential oils', 'None added', 'Grapefruit peel oil, lavandin, peppermint', 'Fragrance', 'None'],
            ['Base', 'True soap', 'Liquid with olefin sulfonate', 'Soap base', 'Syndet (isethionate)'],
            ['Watch for', 'Drying; stings on broken or intimate skin', 'Pump clogging on a thick batch; the Amazon listing says "Unscented" and "Persimmon & Green Tea" scent at once', 'Scented', 'Reports of a smell after a reformulation'],
        ],
    )
    questions = faq([
        (
            'Does persimmon soap work on night-sweat odor?',
            'Some r/Perimenopause users say it helps ("It knocks out all of the funk, regardless of source"). The study only measured musty 2-nonenal, so treat sweat odor as a separate job.',
        ),
        (
            'Is the Amazon Mirai the same as the website\'s?',
            'One r/AskWomenOver60 buyer who bought both wrote, "it seems to be the same." Mirai itself warns about counterfeits, so check "Sold by" every time.',
        ),
        (
            'Can persimmon soap replace deodorant?',
            'A few Reddit users say it did for them. It does not reduce sweating. An antiperspirant does.',
        ),
    ])
    return f'''<h2 id="label-check">The 60-second label check</h2>
<p>Flip the box and look for four things.</p>
<ol>
<li><strong>Persimmon tannin or Diospyros kaki in the ingredient list.</strong> "Persimmon fragrance" or "persimmon scent" is not the same thing. As one r/Menopause commenter put it (25 upvotes): "It's not about the scent of persimmon that removes the 2-nonenal, its the tannins."</li>
<li><strong>Green tea (Camellia sinensis) alongside it.</strong> The one published human study used a blend that included green tea.</li>
<li><strong>Fragrance, parfum or essential oils.</strong> Japan-made does not mean unscented. Pelican's Kakishibu family soap from Japan lists fragrance.</li>
<li><strong>Who sells it.</strong> Mirai Clinical's own site carries a "Beware of Counterfeits" banner. On Amazon, check that "Sold by" names the brand or Amazon before you buy.</li>
</ol>
{quote('I see so many Chinese ones on Amazon but scared to try those.', 'r/CanSkincare')}
<h2>What the evidence actually covers</h2>
<p>The study brands quote is a 2012 Suntory paper in a Japanese journal. Twenty men aged 43 to 75 washed daily with a soap containing a polyphenol blend from oolong tea, tiencha, green tea and astringent persimmon. After four weeks, measured 2-nonenal dropped and odor scores improved.</p>
<p>What it did not test: women, persimmon on its own, or any soap you can buy today. Mirai's "97%" figure comes from Mirai, not from that paper. The fair read: a reasonable, low-risk thing to try on a musty smell, not a guaranteed fix.</p>
<h2>Which smell do you have?</h2>
{smell}
<h2>The 3 picks</h2>
<div class="solution-grid three">{washes}</div>
<h2>Side by side</h2>
{compare}
<h2>Where to use it (and where not to)</h2>
<ul>
<li><strong>Yes:</strong> back of neck, behind ears, upper back and chest, underarms. Mirai's own instructions point to the back of the neck and behind the ears first.</li>
<li><strong>Use less:</strong> whole-body daily washing. "I do find that it's kind of drying, so I just use on the areas that I think cause the most odor. Then I use a regular, moisturizing bodywash all over." (r/Menopause, from a thread with 673 upvotes)</li>
<li><strong>No:</strong> the vulva. One r/Menopause user tried it there: "MAN I will never do that again!" ACOG advises plain fragrance-free soap or water on the vulva and stopping soap on the inner vulva if it feels irritated. Our <a href="/gentle-care/">gentle-care guide</a> covers this.</li>
</ul>
<h2>Why it might "stop working"</h2>
<ul>
<li><strong>Your clothes still smell.</strong> Reddit users on r/laundry and r/AskWomenOver60 say the smell stayed in collars and pillowcases until they changed detergent too.</li>
<li><strong>The smell is sweat, not nonenal.</strong> Odor that appears during a hot flash and fades after is usually sweat odor; see our <a href="/underarm-products/">underarm guide</a>.</li>
<li><strong>It lasted a day, then came back.</strong> "It works for most of the day, but by the time 24 hours is up I am back at square one again," one buyer wrote about a cheap goat-milk persimmon bar. Re-check the label against the four points above.</li>
</ul>
<h2>Quick questions</h2>
{questions}
<p class="note-small">Sources: Tatsuguchi I. et al., "Preventive effect against the aged men's body odor by the soap containing polyphenol," J-STAGE (2012); ACOG, "Vulvovaginal Health" FAQ; Mirai Clinical and Pelican ingredient lists. Checked December 1, 2026. Reddit lines are personal reports, not clinical tests. General information, not medical advice.</p>'''


def itchy_graph():
    return [
        {
            '@type': 'Article',
            'headline': 'Itchy after every shower?',
            'description': 'Dry, itchy skin after every shower? Compare fragrance-free washes and bars for menopause skin, plus the fragrance-free labels that still list essential oils.',
            'author': {'@type': 'Person', 'name': 'Ryan Moalemi', 'url': 'https://menopausewash.com/about/'},
            'dateModified': '2026-12-01',
            'mainEntityOfPage': 'https://menopausewash.com/dry-itchy-skin/',
        },
        {
            '@type': 'ItemList',
            'name': 'Washes for itchy skin after showering',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Vanicream Gentle Body Wash'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Vanicream Cleansing Bar'},
                {'@type': 'ListItem', 'position': 3, 'name': 'Dove Sensitive Skin Beauty Bar'},
                {'@type': 'ListItem', 'position': 4, 'name': 'Avène XeraCalm A.D Lipid-Replenishing Cleansing Oil'},
            ],
        },
        {
            '@type': 'FAQPage',
            'mainEntity': [
                {
                    '@type': 'Question',
                    'name': 'Is a bar or a liquid better for menopausal dry skin?',
                    'acceptedAnswer': {'@type': 'Answer', 'text': 'Format matters less than the first ingredient. A syndet bar (isethionate first) behaves much like a gentle liquid. A true soap bar is more drying.'},
                },
                {
                    '@type': 'Question',
                    'name': 'Why do I itch more since perimenopause?',
                    'acceptedAnswer': {'@type': 'Answer', 'text': 'Skin dryness and itch are commonly reported in perimenopause, and dry skin is more sensitive. If dryness continues after the shower steps, or the itch is widespread, keeps you awake or comes with a rash, see a board-certified dermatologist.'},
                },
                {
                    '@type': 'Question',
                    'name': 'Does dermatologist recommended mean fragrance-free?',
                    'acceptedAnswer': {'@type': 'Answer', 'text': 'No. Check the ingredient list for fragrance, parfum and plant oils every time you buy.'},
                },
            ],
        },
    ]


def persimmon_graph():
    return [
        {
            '@type': 'Article',
            'headline': 'Is your persimmon soap the real thing?',
            'description': 'Persimmon soap for musty menopause odor: what to look for on the label, where to use it, why it dries some skin, and what the one human study actually tested.',
            'author': {'@type': 'Person', 'name': 'Ryan Moalemi', 'url': 'https://menopausewash.com/about/'},
            'dateModified': '2026-12-01',
            'mainEntityOfPage': 'https://menopausewash.com/persimmon-soap-check/',
        },
        {
            '@type': 'ItemList',
            'name': 'Persimmon soap label check picks',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Mirai Clinical Deodorizing Persimmon Soap, Unscented'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Mirai Clinical Purifying & Deodorizing Body Wash with Persimmon'},
                {'@type': 'ListItem', 'position': 3, 'name': 'Dove Sensitive Skin Beauty Bar'},
            ],
        },
        {
            '@type': 'FAQPage',
            'mainEntity': [
                {
                    '@type': 'Question',
                    'name': 'Does persimmon soap work on night-sweat odor?',
                    'acceptedAnswer': {'@type': 'Answer', 'text': 'Some readers say it helps with funk from more than one source. The published study only measured musty 2-nonenal, so treat sweat odor as a separate job.'},
                },
                {
                    '@type': 'Question',
                    'name': 'Is the Amazon Mirai the same as the website\'s?',
                    'acceptedAnswer': {'@type': 'Answer', 'text': 'One buyer who bought both wrote that it seemed to be the same. Mirai warns about counterfeits, so check Sold by every time.'},
                },
                {
                    '@type': 'Question',
                    'name': 'Can persimmon soap replace deodorant?',
                    'acceptedAnswer': {'@type': 'Answer', 'text': 'A few Reddit users say it did for them. It does not reduce sweating. An antiperspirant does.'},
                },
            ],
        },
    ]


def about_page():
    return f'''<div class="wrap"><div class="breadcrumbs"><a href="/">Home</a> / About</div>
<header class="article-head"><span class="eyebrow">About</span><h1>Who runs this site</h1>
<p class="dek">Ryan Moalemi writes these guides and checks the ingredient lists behind them.</p></header>
<article class="article-body">
<p>Ryan Moalemi runs this site. Questions about a page, a correction, or privacy go to <a href="mailto:ryan@menopausewash.com">ryan@menopausewash.com</a>. The <a href="/contact/">contact page</a> explains what that inbox is for.</p>
<h2>How a product gets onto a page</h2>
<p>Guides start from questions people actually ask: a change in body odor, dry skin after showering, or a label that is hard to trust. Products are compared from published ingredient lists and source-linked community discussions. A commission rate does not decide which product is included, and a product is not described as tested here unless a specific check is named.</p>
<p>The method, the sentiment scores, and the photography rules are on <a href="/our-method/">how we research</a>. Named sources are collected on the <a href="/sources/">sources page</a>.</p>
<h2>How ingredient lists are checked</h2>
<ul>
<li>The ingredient list is the record. A word on the front of the bottle, including "fragrance-free," "unscented," "gentle," or "for atopic skin," is not enough on its own.</li>
<li>Checks look for fragrance, parfum, essential oils, and plant oils that smell, including when those oils sit inside a product whose title says fragrance-free.</li>
<li>Sulfate detergents, true soap bases, and acids are called out when they change who a wash is for.</li>
<li>The date of a check stays on the guide. Formulas change, so the package in your hand wins over an older page.</li>
</ul>
<h2>What these pages are not</h2>
<p>These guides are general information for adults. They are not medical advice, a diagnosis, or a treatment plan, and they have not been reviewed by a clinician. A wash can clean skin. It cannot explain every cause of odor, itch, or a rash.</p>
<p>New, persistent, or severe symptoms belong with a clinician, especially unusual discharge, bleeding after menopause, pain, or an itch that keeps you awake. <a href="/when-to-get-checked/">When to get checked</a> is the page for that decision. Do not send personal health details and expect a clinical reply.</p>
<h2>Research help, and who is responsible</h2>
<p>Preparing these guides includes automated research tools and AI-assisted drafting. Ryan Moalemi reviews what is published and is the person accountable for it. The byline on a guide names him. These pages do not use a generated portrait as his photo.</p>
<h2>How the site is funded</h2>
{DISCLOSURE}
<p>The full explanation is on the <a href="/affiliate-disclosure/">affiliate disclosure</a>. You can use the guides without buying anything.</p>
<p>If you want to compare washes, start with the <a href="/external-washes/">body-wash comparison</a>.</p>
</article></div>'''


def contact_page():
    return '''<div class="wrap"><div class="breadcrumbs"><a href="/">Home</a> / Contact</div>
<header class="article-head"><span class="eyebrow">Contact</span><h1>Contact</h1>
<p class="dek">Email Ryan Moalemi about these guides, a correction, or a privacy question.</p></header>
<article class="article-body">
<p>Write to <a href="mailto:ryan@menopausewash.com">ryan@menopausewash.com</a>.</p>
<h2>Useful notes</h2>
<ul>
<li>Name the page and the product if you are reporting a label change or a mistake.</li>
<li>Privacy questions about this site go to the same address. The <a href="/privacy/">privacy notice</a> describes what the pages collect.</li>
<li>This inbox is not a medical service. Please do not send symptoms expecting a diagnosis or a treatment plan. <a href="/when-to-get-checked/">When to get checked</a> explains when to talk with a clinician.</li>
</ul>
<p>Ryan Moalemi runs the site. <a href="/about/">Read how the guides are checked</a>.</p>
<p>If you are comparing washes, start with the <a href="/external-washes/">body-wash comparison</a>.</p>
</article></div>'''


def pages():
    itchy_title = "Itchy After Showering in Menopause? Body Washes That Don't Strip Skin"
    itchy_description = 'Dry, itchy skin after every shower? Compare fragrance-free washes and bars for menopause skin, plus the "fragrance-free" labels that still list essential oils.'
    persimmon_title = 'Is Your Persimmon Soap Real? A 60-Second Label Check for Menopause Odor'
    persimmon_description = 'Persimmon soap for musty menopause odor: what to look for on the label, where to use it, why it dries some skin, and what the one human study actually tested.'
    return [
        (
            '/about/',
            'About Ryan Moalemi',
            'Ryan Moalemi runs these guides, how ingredient labels are checked, and the line between general information and medical advice.',
            about_page(),
        ),
        (
            '/contact/',
            'Contact',
            'Email Ryan Moalemi at ryan@menopausewash.com about these guides, a correction, or a privacy question.',
            contact_page(),
        ),
        (
            '/dry-itchy-skin/',
            itchy_title,
            itchy_description,
            article_page(
                'Dry, itchy skin',
                'Itchy after every shower?',
                'Your wash may be the problem, even the "gentle" one.',
                '#washes',
                'See the 4 washes',
                itchy_body(),
                itchy_graph(),
            ),
        ),
        (
            '/persimmon-soap-check/',
            persimmon_title,
            persimmon_description,
            article_page(
                'Persimmon soap',
                'Is your persimmon soap the real thing?',
                'Persimmon scent does nothing for that musty smell. The tannin does.',
                '#label-check',
                'Do the 60-second check',
                persimmon_body(),
                persimmon_graph(),
            ),
        ),
    ]
