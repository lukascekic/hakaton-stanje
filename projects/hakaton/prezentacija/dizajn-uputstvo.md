# Design instructions for agents

Read this before you touch the slides or build any user interface in this project. The goal is work that looks made by this team for this problem, not generated. A jury that sees a generic AI look assumes the thinking was generic too.

These are defaults. Deviate when the task needs it, and say why.

## Slides

The slide design is fixed in `napravi.py`. You do not design slides; you write their content.

- **Edit only `sadrzaj.json`,** then run `python3 napravi.py` (add `--minutes 3` for the short version). Do not change fonts, colours, positions or slide kinds in the script unless a person asks for it.
- **If the script rejects a text as too long, shorten the text.** Do not raise the limit.
- **Every headline is a full sentence that states the point.** "Search now takes one step instead of twelve", not "Search improvements". The rest of the slide is the evidence for that sentence.
- **One point per slide.** If you need "and", it is two slides, or one of the two points is not needed.
- **Show the real product.** Use a real screenshot or a real number. A chart goes in as an image on an `evidence` slide: one message per chart, labels on the data rather than in a legend, the accent colour only for the series that matters, no 3D and no gradients.
- **Only numbers we measured,** on the version we are showing. Say on what and how.
- **Plain words.** No "revolutionary", "seamless", "leverage", "empower", "next-generation". No emoji. No exclamation marks.
- **Say what is prepared.** If a step in the demo uses prepared data or a stored response, the "How it works" slide says so.

## User interface

There is no template here, so these rules do the work the script does for slides.

**If we are building a plugin or an extension, look native.** Use the host platform's standard components, spacing, icons and wording, and none of your own styling. For an IntelliJ plugin that means the IntelliJ Platform UI Guidelines, whose stated purpose is to "create consistent and usable interfaces for IntelliJ IDEs or plugins": https://plugins.jetbrains.com/docs/intellij/ui-guidelines-welcome.html. A plugin that looks like part of the IDE reads as finished; one with its own colours reads as a demo.

**If we are building a standalone tool or web page:**

- **Start with the working screen.** No landing page, no hero section, no tagline. The first thing on screen is the thing the user does.
- **Design for the one flow we demo.** Every element on that path earns its place; everything else can be plain or absent.
- **One accent colour, used for one purpose** (the primary action or the result). Neutral everything else.
- **Real content in every state.** Real file names, real code, real numbers from our data. Never placeholder text.
- **Dense and calm, like a developer tool.** Our audience uses IDEs all day. Small consistent spacing, aligned edges, visible keyboard shortcuts where they exist.
- **Label things with what they do.** "Run on this file", not "Get started". Errors say what happened and what to do next.
- **Show state honestly.** Loading, empty and failed states exist and are visible; a slow call shows that it is running.

**Avoid, because these are what a generated interface looks like:**

- purple-to-blue gradients, glowing or "glass" panels, neon on dark;
- emoji or sparkle icons standing in for real icons;
- a centred headline with a subtitle and two buttons;
- three equal cards in a row explaining features;
- every corner heavily rounded and every box with a soft shadow;
- a component library left exactly at its default theme;
- marketing copy inside the product.

**Before you call a screen done,** look at it as a stranger for five seconds: is it clear what this is for and what to do first? If not, remove things until it is.

## Where these rules come from

The headline rule follows the assertion-evidence slide structure cited in the research report `dr-4`; that report notes the study found lower perceived cognitive workload and no measured gain in understanding. The "look native" rule points to the official IntelliJ guidelines page. The rest, including the avoid list, is the judgement of the model that wrote this file and has not been tested with a jury. Treat it as a starting point and overrule it when a person on the team disagrees.
