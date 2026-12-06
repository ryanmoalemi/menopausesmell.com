# Quiz entry study and finder update

Reviewed December 5, 2026 (America/Los_Angeles). Source: [Addi / Ecomvikings on X](https://x.com/Ecomvikings/status/2129254631251366271), read through the owner's signed-in browser, including both attached comparison images. These observations concern design, not independently measured conversion performance.

## All four examples

| Brand and verified entry | Observed design | Useful lesson |
| --- | --- | --- |
| [Frøya](https://froyaorganics.com/pages/quiz) | Question immediately visible; concern photo tiles; explicit question count and progress. Followed through question 5 of 8. | Start with a familiar concern and make the remaining effort clear. |
| [HiStrips](https://histrips.com/pages/quiz1) | “20-second quiz” promise; three questions; full-width answer rows; Back; answer-specific result. Completed a synthetic Me → snoozing → 1–2 times path. | Easy first question, a clear reading order and a result that recalls the answers. |
| [Resilia](https://resilia.shop/pages/the-wellness-quiz) | Photo/promise/Start Quiz landing; opens [eight-question flow](https://resilia.shop/pages/take-the-quiz) after an educational screen. Inspected the first question. Landing says both 30-second results and approximately three minutes in its explanation. | State the payoff clearly; avoid contradictory timing promises. |
| [Lymphoria](https://lymphoria.co/pages/personalize-plan-quiz?pb=0) | Promise-led photo hero and Find out more button; subsequent educational screens before questions. Inspected the opening and two following screens. | A strong hierarchy helps, but additional sales screens delay our requested product task. |

Review counts, timing claims, popularity figures and health claims belong to the source brands and were not independently verified. No claims or testimonials were copied into Menopause Wash. The Lymphoria `/collections/quiz` page is an offer page, not the entry pictured in the X post.

## Applied to Menopause Wash

- Opening promise now names the product outcome: “Find your next product for menopause odor.”
- Short supporting line explains the matching inputs: concern, skin needs and previous unsuccessful products.
- Added factual “Free · No email required” reassurance beside the promise on desktop and beneath it on mobile. No additional start screen or email gate.
- First-step choices use a single reading column on ordinary desktop and taller mobile viewports. Mobile choices use the full available width. Short phone/in-app and landscape layouts keep the compact grid so the six choices remain visible.
- Preserved the existing route-aware progress, Back, body selection on desktop, recommendation engine, sourced benefits/reviews, numbered expanded extras, direct Amazon destinations, and affiliate identifier.

The goal is easier comprehension and lower hesitation. Conversion lift requires traffic data; this review does not establish a numeric conversion rate or a 9/10 or 10/10 performance claim.

## Verification

- Existing JavaScript suite: 100 passed, 0 failed. Existing Python build/data suite: 20 passed.
- Preview build and validation: all 29 generated pages passed structural/link/asset checks.
- Browser opening checks: 320×740, 375×740, 390×844, 320×568, 360×560, 390×600, 430×700, 768×1024, 1024×600, 1093×614, 1366×768 and 740×390. All six choices and Continue were visible, with no horizontal overflow or inner question scrolling. An initial 3px bottom-padding overflow at 740px height was removed; verified total page height 739px at 320×740.
- Completed synthetic small-mobile path: Underarms → The smell → Fragrance bothers me → Body wash. Four recommendations rendered with working images, direct `/dp/` Amazon links containing `menopausewash-20`, visible additional options, and preserved selection on Back.
- This is Chromium responsive-layout QA. It is not testing on physical iOS/Android devices or inside Instagram, Facebook, TikTok or X apps. No purchases were made.

## Transfer to SmallSpaceGreens / preparedness

Use the same principles in a separate focused update: a specific outcome, honest question count, easy first choice, factual reassurance and a result that explains the user's constraints. For SmallSpaceGreens, center light, space and what the user wants to grow. For preparedness, center the household and disruption. Do not copy supplement claims, invented ratings, fake research scans or unnecessary lead gates.
