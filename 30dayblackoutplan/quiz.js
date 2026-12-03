(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", function () { api.mount(); });
    } else {
      api.mount();
    }
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  // Leave empty until Stripe Checkout exists. A https URL sends the results button there.
  var STRIPE_CHECKOUT_URL = "";

  var questions = [
    {
      id: "pipes",
      severity: 6,
      short: "Pipes and shut-offs",
      prompt: "The sink on an outside wall. If a hard freeze hits during an outage, which of these is true in your house?",
      why: "Day 14 is one exposed water line you can reach, under a sink on an outside wall or along a dry unheated space. You measure the pipe and fit a matching split foam sleeve, and you leave the valve reachable. On the shopping list a 6-foot foam sleeve is $3.00–$4.46. One or two sleeves are the Day 14 supply cost, $3.00–$8.92. The guide is plain about the limit: a sleeve slows heat loss, and during a long outage a protected pipe can still freeze. If a pipe bursts, you use the water shut-off only if you can reach it safely, and you keep away from water near electricity.",
      where: "Day 14, Pipe Freeze & Warm Room Prep, and Day 05, Utility Shut-Offs & Map. The Fridge Command Sheet (page 32) has blank lines for the main water shutoff and the electric breaker panel.",
      options: [
        { id: "bare", score: 0, label: "The pipes under that sink are bare, and I would have to search for the main water shut-off." },
        { id: "known-bare", score: 1, label: "I could find the main shut-off, but those pipes are still bare." },
        { id: "sleeved-unlabeled", score: 1, label: "Those pipes have a foam sleeve, but the water shut-off and breaker panel are not written down where someone else could use them." },
        { id: "ready", score: 2, label: "A split foam sleeve is on the exposed pipe, the valve is still reachable, and a card names the main water shut-off and the breaker panel." }
      ]
    },
    {
      id: "food",
      severity: 4,
      short: "Fridge and freezer",
      prompt: "The power has been out and the fridge door has stayed closed. How would you decide what to keep?",
      why: "A closed refrigerator holds about 4 hours. A half-full closed freezer holds about 24 hours. A full closed freezer holds about 48 hours. Those are the FoodSafety.gov holding times printed on the Cold Food: Keep or Toss? sheet. After four hours without power, discard refrigerated perishables. If you tracked the temperature, discard perishables that were above 40°F for two hours or more, or for one hour if the room was above 90°F. Never taste food to decide whether it is safe. Day 09 is the cooler: if the outage will last beyond about four hours, move perishables while they are still cold and keep the cooler at 40°F or colder.",
      where: "Day 09, Cooler & Fridge Transfer. Printable Cold Food: Keep or Toss? kitchen reference (page 34), sourced from FoodSafety.gov. The Fridge Command Sheet (page 32) has the outage start time and a Cooler by (+4 hr) line.",
      options: [
        { id: "taste", score: 0, label: "I would open it, smell a few things, and taste anything that still seems fine." },
        { id: "unsure", score: 1, label: "I would keep the doors closed, but I do not know the fridge or freezer time limits." },
        { id: "times", score: 2, label: "About 4 hours for a closed fridge, 24 hours for a half-full freezer, and 48 hours for a full freezer. I would not taste food to check." }
      ]
    },
    {
      id: "gas",
      severity: 1,
      short: "Gas smell",
      prompt: "You smell gas in the house. What happens first?",
      why: "Day 05 says if you smell gas, leave immediately. Call the gas utility or 911 from outside, away from the building. Leave the gas off, and leave the restart to the utility. The Fridge Command Sheet (page 32) says the same for a gas odor: take everyone outside, call from a safe place, and leave switches and phones alone. Staying in to hunt for the leak, with a switch, a flashlight, or a phone, is the delay that rule is written to avoid.",
      where: "Day 05, Utility Shut-Offs & Map, safety rule. The same instruction is the first block on the Fridge Command Sheet, page 32.",
      options: [
        { id: "stay", score: 0, label: "I would stay inside and flip a switch, turn on a flashlight, or use my phone to find the leak." },
        { id: "back-inside", score: 1, label: "I would step outside, then come back in to call so I could describe where the smell is." },
        { id: "out", score: 2, label: "Everyone gets out immediately. Switches and phones stay untouched. The call to the gas utility or 911 happens outside, away from the building." }
      ]
    },
    {
      id: "power",
      severity: 2,
      short: "Power and heat",
      prompt: "If the house is dark and getting cold, which of these is closest to your setup?",
      why: "Day 07 measures a generator spot, with the generator off, at least 20 feet from every home, including a neighbor’s. Exhaust is aimed away from doors, windows, and vents. Never run a fuel-burning generator in a home or garage, and never plug it into a wall outlet. If that outdoor spot fails, the guide moves you to a battery setup rated for indoor use. Day 16 says never heat a room with a gas oven, and grills, camp stoves, and outdoor heaters stay outdoors. Day 10 says never burn charcoal or use a camp stove in a home, garage, tent, or other enclosed space, because carbon monoxide can kill. If a CO alarm sounds, Day 06 says get everyone outside to fresh air, call 911, and stay out until responders clear the home.",
      where: "Day 07, Generator & Indoor Power Safety. Day 16, Heat & Cold Refuge Plan. Day 10, Safe Outdoor Cooking. Day 06, Smoke & CO Alarms, for the alarm response.",
      options: [
        { id: "indoors", score: 0, label: "I might run a generator in the garage, or warm the kitchen with the gas oven, a grill, or a camp stove." },
        { id: "unmeasured", score: 1, label: "The generator would stay outdoors, but I have not measured 20 feet from the house or pointed the exhaust away from doors, windows, and vents." },
        { id: "measured", score: 2, label: "A fuel generator stays at least 20 feet from every home, with the exhaust aimed away from doors, windows, and vents. I would not heat a room with a gas oven, grill, or camp stove." },
        { id: "battery", score: 2, label: "I have no generator. I would use a battery setup rated for indoor use, and I would not heat with an oven, grill, or camp stove." }
      ]
    },
    {
      id: "light",
      severity: 5,
      short: "First minute of darkness",
      prompt: "It is the middle of the night and the lights go out. What can you reach before you walk through the dark?",
      why: "Day 04 puts a headlamp within reach of the bed and a flashlight by the exit, then has you try both and stage the spare batteries. The safety rule is to use a light before walking through a dark room, and to keep candles packed away during a blackout. The Day 30 drill starts the same way: flashlight in hand before you switch off a room light.",
      where: "Day 04, Lights, Power Bank & Radio. The shopping checklist (pages 35–36) lists the bedside headlamp and the exit flashlight. Day 30, Lights-Out Household Drill, uses that exit light.",
      options: [
        { id: "candles", score: 0, label: "Candles or matches in a drawer. I would go find those." },
        { id: "somewhere", score: 1, label: "There is a flashlight somewhere in the house, not one by the bed or the exit." },
        { id: "placed", score: 2, label: "A headlamp is within reach of the bed, a flashlight is by the exit, and I have tried both." }
      ]
    },
    {
      id: "medical",
      severity: 3,
      short: "Medicine and medical power",
      prompt: "Before an outage, what is written down for refrigerated medicine or a device that needs power?",
      why: "Day 02 is the medication list: names, strengths, doses, allergies, and a paper copy for a wallet. For refrigerated medicine, you ask the pharmacist for the exact storage limits and the outage instructions, and you write the answers down. If the fridge gets warm, you record how warm and for how long, then ask whether that specific medicine can still be used. Day 03 is the device someone depends on: an approved backup and its runtime, or a confirmed ride to powered care, with the departure time agreed before the power fails. This check is not medical advice. The pharmacist and the care team own those instructions.",
      where: "Day 02, Medication Plan, and Day 03, Medical Power Backup. Printables: the Wallet Medication Card (page 33) and the powered-care lines on the Fridge Command Sheet (page 32).",
      options: [
        { id: "later", score: 0, label: "We would sort out the cold medicine and the backup power after the lights go out." },
        { id: "list-only", score: 1, label: "We have a medication list, but not the pharmacist’s outage storage limits, and no backup or ride for a powered device." },
        { id: "written", score: 2, label: "The pharmacist’s storage limits are written down. For a powered device, there is an approved backup or a planned ride to powered care before it runs low." },
        { id: "none", score: 2, label: "No one here uses refrigerated medicine or a powered medical device." }
      ]
    }
  ];

  var tiers = [
    { id: "high", max: 41, label: "High Exposure", summary: "Several of the ordinary failure points that do the real damage in a home outage are still open." },
    { id: "partial", max: 74, label: "Partial Coverage", summary: "Part of the house is already covered. The open items are the ones the guide treats as hands-on missions, not as gear to stockpile." },
    { id: "ready", max: 100, label: "Well Prepared", summary: "On these six failure points, the house is largely already set up the way the guide describes." }
  ];

  function tierFor(score) {
    for (var i = 0; i < tiers.length; i++) {
      if (score <= tiers[i].max) return tiers[i];
    }
    return tiers[tiers.length - 1];
  }

  function evaluate(answerIds) {
    if (!Array.isArray(answerIds) || answerIds.length !== questions.length) {
      throw new Error("Expected one answer for each of the 6 questions.");
    }
    var items = questions.map(function (question, index) {
      var option = null;
      for (var i = 0; i < question.options.length; i++) {
        if (question.options[i].id === answerIds[index]) option = question.options[i];
      }
      if (!option) throw new Error("Unknown answer for " + question.id);
      return { question: question, option: option, points: option.score };
    });
    var raw = items.reduce(function (sum, item) { return sum + item.points; }, 0);
    var max = questions.length * 2;
    var score = Math.round((raw / max) * 100);
    var gaps = items.filter(function (item) { return item.points < 2; }).slice().sort(function (a, b) {
      if (a.points !== b.points) return a.points - b.points;
      return a.question.severity - b.question.severity;
    });
    return {
      score: score,
      raw: raw,
      max: max,
      tier: tierFor(score),
      items: items,
      gaps: gaps.slice(0, 3),
      gapCount: gaps.length
    };
  }

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text != null) node.textContent = text;
    return node;
  }

  function prefersReducedMotion() {
    return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  }

  function mount() {
    var rootNode = document.getElementById("quiz-root");
    var track = document.getElementById("quiz-track");
    if (!rootNode || !track) return;

    var state = { step: 0, answers: questions.map(function () { return null; }) };

    var start = document.querySelector("[data-start-check]");
    if (start) {
      start.addEventListener("click", function (event) {
        event.preventDefault();
        document.getElementById("quiz-root").scrollIntoView({ behavior: prefersReducedMotion() ? "auto" : "smooth", block: "start" });
        var title = document.getElementById("question-title");
        if (title) title.focus({ preventScroll: true });
      });
    }

    document.querySelectorAll("[data-checkout]").forEach(function (button) {
      button.setAttribute("data-stripe-checkout-url", STRIPE_CHECKOUT_URL);
      button.addEventListener("click", onCheckout);
    });

    document.getElementById("checkout-close").addEventListener("click", closeCheckout);
    document.getElementById("checkout-modal").addEventListener("click", function (event) {
      if (event.target.id === "checkout-modal") closeCheckout();
    });
    document.addEventListener("keydown", function (event) {
      var modal = document.getElementById("checkout-modal");
      if (modal.hidden) return;
      if (event.key === "Escape") closeCheckout();
      if (event.key === "Tab") trapCheckoutFocus(event);
    });

    render();

    function renderTrack() {
      var steps = track.querySelectorAll("[data-step]");
      steps.forEach(function (step) {
        var index = Number(step.getAttribute("data-step"));
        var isUnlock = step.hasAttribute("data-unlock");
        step.classList.remove("is-current", "is-done", "is-open");
        if (isUnlock) {
          if (state.step === questions.length) step.classList.add("is-current", "is-open");
          step.setAttribute("aria-current", state.step === questions.length ? "step" : "false");
          return;
        }
        if (index < state.step) step.classList.add("is-done");
        if (index === state.step) step.classList.add("is-current");
        step.setAttribute("aria-current", index === state.step ? "step" : "false");
      });
    }

    function render() {
      renderTrack();
      rootNode.replaceChildren();
      if (state.step >= questions.length) renderResults();
      else renderQuestion();
    }

    function renderQuestion() {
      var question = questions[state.step];
      var panel = el("div", "panel");
      var kicker = el("p", "kicker", "Question " + (state.step + 1) + " of 6");
      var title = el("h3", "question");
      title.id = "question-title";
      title.tabIndex = -1;
      var sr = el("span", "sr-only", "Question " + (state.step + 1) + " of 6. " + question.short + ". ");
      title.append(sr, document.createTextNode(question.prompt));

      var group = el("div", "options");
      group.setAttribute("role", "radiogroup");
      group.setAttribute("aria-labelledby", "question-title");

      question.options.forEach(function (option) {
        var label = el("label", "option");
        var input = document.createElement("input");
        input.type = "radio";
        input.name = "answer";
        input.value = option.id;
        if (state.answers[state.step] === option.id) input.checked = true;
        var mark = el("span", "option-mark");
        mark.setAttribute("aria-hidden", "true");
        var text = el("span", "option-text", option.label);
        label.append(input, mark, text);
        group.append(label);
      });

      var error = el("p", "form-error");
      error.id = "answer-error";
      error.hidden = true;

      var actions = el("div", "quiz-actions");
      if (state.step > 0) {
        var back = el("button", "btn btn-ghost", "Back");
        back.type = "button";
        back.addEventListener("click", function () {
          state.step -= 1;
          render();
          focusQuestion();
        });
        actions.append(back);
      }
      var next = el("button", "btn", state.step === questions.length - 1 ? "See my score and fix plan" : "Next question");
      next.type = "button";
      next.addEventListener("click", function () {
        var selected = group.querySelector("input:checked");
        if (!selected) {
          error.hidden = false;
          error.textContent = "Choose the line that matches your house.";
          group.setAttribute("aria-invalid", "true");
          group.setAttribute("aria-describedby", "answer-error");
          return;
        }
        state.answers[state.step] = selected.value;
        state.step += 1;
        render();
        if (state.step >= questions.length) focusResults();
        else focusQuestion();
      });
      actions.append(next);
      panel.append(kicker, title, group, error, actions);
      rootNode.append(panel);
    }

    function pointLabel(points) {
      if (points === 2) return "Covered";
      if (points === 1) return "Partial";
      return "Open";
    }

    function renderResults() {
      var result = evaluate(state.answers);
      var panel = el("div", "panel results");
      var kicker = el("p", "kicker", "Your Readiness Score & Fix Plan");
      var title = el("h3", "question");
      title.id = "results-title";
      title.tabIndex = -1;
      title.textContent = result.tier.label;

      var meter = el("div", "meter meter-" + result.tier.id);
      meter.setAttribute("role", "meter");
      meter.setAttribute("aria-valuemin", "0");
      meter.setAttribute("aria-valuemax", "100");
      meter.setAttribute("aria-valuenow", String(result.score));
      meter.setAttribute("aria-valuetext", result.score + " out of 100, " + result.tier.label);
      meter.setAttribute("aria-labelledby", "results-title");
      var scoreRow = el("div", "score-row");
      var number = el("p", "score-number");
      var value = el("span", null, String(result.score));
      var denom = el("span", "score-denom", " / 100");
      number.append(value, denom);
      var tierName = el("p", "tier-name", result.tier.label);
      scoreRow.append(number, tierName);
      var bar = el("div", "meter-bar");
      var fill = el("span", "meter-fill");
      fill.style.width = result.score + "%";
      bar.append(fill);
      var scale = el("div", "meter-scale");
      scale.append(el("span", null, "0"), el("span", null, "41"), el("span", null, "75"), el("span", null, "100"));
      var scaleNote = el("p", "meter-note", "High Exposure through 41. Partial Coverage from 42 to 74. Well Prepared from 75 to 100. Each question counts the same, and a partial answer counts half.");
      meter.append(scoreRow, bar, scale, scaleNote);

      var summary = el("p", "result-summary", result.tier.summary);

      var ledger = el("ol", "ledger");
      ledger.setAttribute("aria-label", "All six answers");
      result.items.forEach(function (item, index) {
        var row = el("li", "ledger-" + pointLabel(item.points).toLowerCase());
        var name = el("span", "ledger-name", (index + 1) + ". " + item.question.short);
        var status = el("span", "ledger-status", pointLabel(item.points));
        row.append(name, status);
        ledger.append(row);
      });

      panel.append(kicker, title, meter, summary, ledger);

      var gapIntro = el("h4", "gap-heading");
      if (result.gapCount === 0) {
        gapIntro.textContent = "No open failure points in these six";
        panel.append(gapIntro);
        panel.append(el("p", "gap-lead", "Your answers match the setups in the guide for pipes, food, gas, backup power, light, and medicine. This check does not cover the other missions. Day 01 is still the water reserve. Day 30 is still a lights-out dinner at home."));
      } else {
        gapIntro.textContent = result.gapCount === 1
          ? "The failure point still open"
          : "The failure points still open";
        panel.append(gapIntro);
        var lead = result.gapCount === 1
          ? "One of these six answers is still open."
          : result.gapCount === 6
            ? "All six answers are still open."
            : result.gapCount + " of these six answers are still open.";
        if (result.gapCount > 3) {
          lead += " The three below are the ones to fix first. Every answer is still marked in the list above.";
        }
        panel.append(el("p", "gap-lead", lead));
        result.gaps.forEach(function (gap, index) {
          var card = el("article", "gap");
          card.append(el("p", "kicker", "0" + (index + 1) + "  ·  " + (gap.points === 0 ? "Open" : "Partial")));
          card.append(el("h4", null, gap.question.short));
          var said = el("blockquote");
          said.append(el("p", null, gap.option.label));
          card.append(said);
          card.append(el("p", null, gap.question.why));
          var where = el("p", "where");
          where.append(el("strong", null, "In the plan. "));
          where.append(document.createTextNode(gap.question.where));
          card.append(where);
          panel.append(card);
        });
      }

      panel.append(renderOffer());
      var retake = el("button", "btn btn-ghost retake", "Retake check");
      retake.type = "button";
      retake.addEventListener("click", function () {
        state.step = 0;
        state.answers = questions.map(function () { return null; });
        render();
        document.getElementById("quiz-root").scrollIntoView({ behavior: prefersReducedMotion() ? "auto" : "smooth", block: "start" });
        focusQuestion();
      });
      panel.append(retake);
      rootNode.append(panel);
    }

    function renderOffer() {
      var offer = el("aside", "offer");
      offer.append(el("p", "kicker", "30 Day Blackout Plan"));
      offer.append(el("h4", null, "One mission a day for a regular household."));
      offer.append(el("p", null, "Thirty hands-on missions. Most take 15–30 minutes once the supplies are in hand. Shopping and travel take extra. Day 03 can take 30–60 minutes plus a supplier call. Day 30, the lights-out drill, runs 20–120 minutes. You start with what you already own."));
      var list = el("ul");
      [
        "Cold Food: Keep or Toss? sheet, page 34, with the FoodSafety.gov fridge and freezer times.",
        "Fridge Command Sheet, page 32, for the shut-offs, the outage clock, and the utility numbers.",
        "Wallet Medication Card, page 33, cut and folded from the current labels.",
        "A two-page HAVE vs. BUY shopping list and a 30-day progress tracker."
      ].forEach(function (line) { list.append(el("li", null, line)); });
      offer.append(list);
      var button = el("button", "btn btn-light", "Get the 30 Day Blackout Plan");
      button.type = "button";
      button.id = "results-checkout";
      button.setAttribute("data-stripe-checkout-url", STRIPE_CHECKOUT_URL);
      button.addEventListener("click", onCheckout);
      offer.append(button);
      offer.append(el("p", "fine", "$37 instant access with a 30-day money-back guarantee, pending approval. This preview does not take payment. The button uses an empty Stripe Checkout placeholder."));
      return offer;
    }

    function focusQuestion() {
      var title = document.getElementById("question-title");
      if (title) title.focus({ preventScroll: true });
    }

    function focusResults() {
      var title = document.getElementById("results-title");
      if (title) title.focus({ preventScroll: true });
    }
  }

  var lastFocus = null;

  function checkoutUrl(button) {
    var value = (button.getAttribute("data-stripe-checkout-url") || "").trim();
    if (!value) return "";
    try {
      var url = new URL(value, window.location.href);
      if (url.protocol === "https:" || url.protocol === "http:") return url.href;
    } catch (error) {
      return "";
    }
    return "";
  }

  function onCheckout(event) {
    var button = event.currentTarget;
    var url = checkoutUrl(button);
    if (url) {
      window.location.assign(url);
      return;
    }
    var modal = document.getElementById("checkout-modal");
    lastFocus = button;
    modal.hidden = false;
    document.getElementById("checkout-close").focus();
  }

  function closeCheckout() {
    var modal = document.getElementById("checkout-modal");
    modal.hidden = true;
    if (lastFocus) lastFocus.focus();
  }

  function trapCheckoutFocus(event) {
    var close = document.getElementById("checkout-close");
    if (document.activeElement !== close) close.focus();
    event.preventDefault();
  }

  return { questions: questions, evaluate: evaluate, tierFor: tierFor, mount: mount };
});
