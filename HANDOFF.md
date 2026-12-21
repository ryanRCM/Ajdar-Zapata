# Ajdar Zapata · handoff · 13 Dec 2026 (Zapata Specials section, Honey Teriyaki, cheesy fries; TVs locked in since 3 Dec)

*Start with `CLAUDE.md`. Separate from LAIFE.* Ryan, 26 Nov 2026: "a finalized handoff so we don't lose this", "no more mix-ups".

## The one rule
**`tools/make-menu.py` on `main` is the only true menu.** Every change goes into it first, then into all three outputs below, in the same push. Never work from an old artifact, PDF or picture: the "Ajdar Zapata Screens" artifact (board-1..3) and `menu/Ajdar_Zapata_Boards*.pdf`, `Full_Menu_A4.pdf`, `Takeaway_Flyer_A5.pdf`, `Three_TV_Boards.pdf`, `Vertical_Menu_Boards.pdf` are OLD (Cheddar, Green Sauce, Pepsi, Corn Balls, old prices): reference only.

## The outputs (all from the one list)
| Output | What | How it's made |
|---|---|---|
| **TV board** (the shop's two TVs) | One menu across both TVs: ajdarzapata.co.uk/tv1 (left: Starters \| Zapata Specials \| Sandwiches over Burgers) and /tv2 (right: Doner over Platters \| Shawarma over Hot Dogs \| Sauces, Drinks and the allergy notice small in a side column; since 13 Dec 2026 14:33). To check it as a PDF: `node tools/board-pdf.cjs` → `menu/Ajdar_Zapata_TV_Board.pdf` | `python3 tools/make-sections.py && node tools/sections.cjs && python3 tools/make-sections.py layout`, then `node tools/tv-stills.cjs`, `node tools/check.cjs`, push to `main` |
| **A4 to send out** (double-sided, orange with black ink: the leaflet's palette, 27 Nov) | `menu/Ajdar_Zapata_A4_Double_Sided.pdf` (27 Nov) · artifact "Ajdar Zapata A4 Menu" https://claude.ai/artifact/Lip9yS3R3pBajm6cpGiJEK | `python3 tools/a4-menu.py` → `menu/a4/Main.dc.html` (front), `Back.dc.html` (back); `node tools/a4-pdf.cjs` → the PDF; publish both artboards to that artifact |
| **Leaflet** (A5, double-sided, orange; front: logo, photo, offer, address and phone; back: the whole menu with a photo per section; no ingredients, no allergy notice; Ryan 26, 27 and 29 Nov) | `menu/Ajdar_Zapata_Leaflet_A5.pdf` · artifact "Ajdar Zapata Leaflet" https://claude.ai/artifact/89Tw2CpFz5xUPwB4HESdyz | `python3 tools/leaflet.py` → `menu/leaflet/Main.dc.html` (front), `Back.dc.html` (back); `node tools/a4-pdf.cjs leaflet` → the PDF; publish both artboards to that artifact. The offer box: `OFFER` in `tools/leaflet.py` (Ryan's words from the shop's offer stand; empty = a box asking for it) |
| **Black leaflet** (one A5 sheet, two sides, in the look of Ryan's own cover; Ryan 4 Dec 2026: 15:59 the A5 leaflet in his cover's design; 17:17-17:37 an 8-page booklet; 18:13 "One a5 2 pages the stamp bigger just add the ingredient English", "Only 2 pages"; 18:21 "2 pages not dupe") | **Send Ryan `menu/Ajdar_Zapata_Leaflet_A5_Black.pdf`**: the two A5 sides, nothing else (18:21: "2 pages not dupe": not a sheet with two copies on it) (no artifact) · his cover as he sent it: `menu/Ajdar_Zapata_Menu_Cover.pdf` | `python3 tools/alt-leaflet.py` → `menu/alt/leaflet.html`; `node tools/alt-pdf.cjs leaflet` → both PDFs (it sets the back's text size to the largest that fits). Below: "The black leaflet" |
| **Chef sheet** (A3 landscape, one side, for the kitchen: Persian only, on white in three colours, the board's numbers, Persian names, sizes and ingredients, sauces, drinks; no prices; Ryan 27 Nov) | `menu/Ajdar_Zapata_Chef_Sheet_A3.pdf` · artifact "Ajdar Zapata Chef Sheet" https://claude.ai/artifact/Q4nFQ1S6tyxzziRunRyB3a | `python3 tools/chef-sheet.py` → `menu/chef/Main.dc.html`; `node tools/a4-pdf.cjs chef` → the PDF; publish to that artifact |
| **Phone menu** (/menu/ for everyone else) | `menu/Ajdar_Zapata_Menu.pdf`, 4 orange pages | `python3 tools/make-menu.py && node tools/menu-pdf.cjs && pdftoppm -png -r 130 menu/Ajdar_Zapata_Menu.pdf site/menu/page` |

## Ryan's decisions, 21 Dec 2026 (voice, 18:05)
- **14 Royal Zapata Sandwich + 1 beef patty**, "and that's it" (price unchanged, £21.50). English "..., 2 slices beef salami, 1 beef patty, mushroom, ..."; Persian "... ۲ ورق کالباس گوشت، ۱ برگر گوشت، قارچ ..." (same words as 15). Rebuilt with `tools/build-all.sh`; menu-check: every output matches the list.

## Ryan's decisions, 17 Dec 2026 (voice, 17:26-17:27)
- **Shawarma 29-31: no pitta.** "Get rid of the pita from the wrap", "update the menu board". English ingredients now end "..., in a wrap." (was "wrapped in pitta bread"); Persian "پیچیده در نان." (was "پیچیده در نان پیتا"). Rebuilt everything with `tools/build-all.sh`; all outputs match the list. In the sandbox the fonts had to be installed first (see "Building in a Claude sandbox"), or every panel comes out in fallback fonts and the leaflet back overflows.

## Ryan's decisions, 13 Dec 2026 (voice, 14:19-14:21)
- **ZAPATA SPECIALS (ویژه‌های زاپاتا), a section of its own for all the Zapata items** ("add a specific section just for all the Zapata branded sandwiches ... to the menu board"): **14, 15, 19, 20, 21, 25, 33 moved there** (Ryan chose "all Zapata" and "move them"), numbers unchanged so the chef sheet still matches. Sandwiches are now 11-13, Burgers 16-18, Doner 22-24, Hot Dogs 32, 34-36.
- **TVs:** left = Starters over Sandwiches | **Zapata Specials** (filled dark-red heading, yellow Persian, dark-red number tags; photo `salami-steak-sub`) over Burgers; right = Doner over Platters | Shawarma over Hot Dogs (food columns 1100 wide) | Sauces, Drinks, allergy notice. Text scale 0.646 (was 0.650). "Overall update it and make it nice."
- **14:33 "Text needs to be way bigger ... very visible"** (kept every ingredient, Ryan's choice): bigger, heavier type (names 44, prices 54, Persian names 32/900, ingredients 25/23 bold, darker), the ingredients run across the whole row, the Persian name drops under the English one when they don't fit, and **three narrow columns per TV**: left Starters | Zapata Specials | Sandwiches over Burgers; right Doner over Platters | Shawarma over Hot Dogs | Sauces, Drinks, allergy notice. Text scale 0.740 (was 0.646): names ~33%, ingredients ~45% bigger on screen. Widths found by trying every split (now capped by the side column).
- **16:37: the parmesan one is now 5 Parmesan Fries (چیپس پارمزان, Claude's Persian), under 4 Cheesy Fries; Peri Peri Fries 6, Zapata Loaded Fries 7, Chicken Nuggets 8, Mexican Corn Cup 9, Coleslaw 10.**
- **20:05: 5 Parmesan Fries is £3.99** (was £4.99; Ryan: "actually three ninety nine").
- **Sauces: + Honey Teriyaki** ("Add teriyaki sauce with HONEY"; Persian سس تریاکی عسلی is Claude's).
- **4 Cheesy Fries is with mozzarella, £4.99** (was £3.99; ingredients "Fries with mozzarella."). **New 9 Cheesy Fries with Parmesan £4.99** (number 9 was free; Ryan chose it).
- Printed: A4 front Starters, Sandwiches, Burgers | Zapata Specials, Doner (text K1 1.02, was 1.11, to fit); leaflet back Starters, Zapata Specials, Sandwiches, Burgers, Doner | Platters, Shawarma, Hot Dogs, Sauces, Drinks (K2 0.8, was 0.87; Zapata Specials has no photo there yet); black leaflet starters, Zapata, sandwiches, burgers | doner, platters, shawarma, hot dogs. Chef sheet text K 0.96 (was 0.98) to fit the new item and sauce.

## Ryan's decisions, 26 Nov 2026 (all in the list, all three outputs)
- 32 Hot Dog **£9.50** (was £8.50).
- English "Meat" is **Lamb**: 22 Lamb Doner, 26 Lamb Doner Platter, 29 Lamb Shawarma, and "lamb doner / lamb shawarma" in 22, 24, 25, 26, 28, 29, 31, 34. Persian stays گوشت ("it's fine").
- 6 Zapata Loaded Fries: chips, cheese, olives, **mushroom** & beef salami.
- 19 is **Zapata Fillet Chicken Burger** (Persian فیله برگر مرغ زاپاتا, Claude's, for Mama to check).
- **No NEW or HOUSE SIGNATURE tags** anywhere.
- **Sauces, exactly**: Zapata Special Sauce (added back 15:38, first), Garlic, Garlic & Dill, Spicy Chilli, Ketchup, Mayo, BBQ (Ryan's photo). No Mushroom sauce. BBQ Persian سس باربیکیو is Claude's, for Mama to check.
- **41 is just Ayran (دوغ), £2.00** (15:38; was "Ayran · Sparkling or still" £1.99).
- Pickle sauce stays where it was: 14, 15, 21, 33, 34, 35.
- **TVs show English ingredients on every item that has them** (6, 8, 10, 11-36; not 1-5, 7 or drinks, which have none). Since 29 Nov the Persian ingredients too (below).
- **Phone: 020 8259 4026 only** on printed menus (not 07773 001111). The TVs show no phone number.
- **Allergy notice: exactly the Food Standards Agency sign in the shop** (Ryan, 15:39, with a photo of it: "exactly this"): "Food Allergy or Intolerance? If you have a food allergy, intolerance, or coeliac disease – please speak to the staff about the ingredients in your food and drink before you order. Thank you." English, then the Persian of the same words, on the A4, the TVs and the phone menu (last on the page; on the TVs under Sauces). `menu-check.py` checks all three. (Earlier that day a longer 14-allergens text was used for a few hours; Ryan replaced it with the sign.)
- A4 layout (orange with black ink since 27 Nov): front = Starters, Sandwiches, Burgers, Doner Baguettes; back = Platters, Shawarma, Hot Dogs, then Sauces and Drinks, then address and phone, then the allergy notice. Ingredients in English and Persian. Ryan rejected the TVs' yellow look for the A4.

## Ryan's decisions, 27 Nov 2026
- **TVs: always one menu split across the two monitors.** Left TV: Starters over Sandwiches | Burgers over Doner Baguettes. Right TV: Platters, Shawarma, Hot Dogs in one wide column | **Sauces and Drinks smaller, to the side** (a narrow column), the allergy notice under them. Both TVs at one text size (0.766; was 0.72), so they read as one board. `HALVES`, `SIDE`, `WIDTH` in `tools/make-sections.py`.
- **Leaflet: Ryan's own version** (his PDF of 27 Nov: logo, GRAND OPENING, the food photo, "Food images are illustrative."; back: the wraps, CHICKEN SHAWARMA £5.99 from the list, "Visit Ajdar Zapata" bar) **with an orange background**. The photo is his (`menu/leaflet/photo.jpg`, the wraps cut from it `photo-wraps.jpg`). The loyalty card stays at the bottom of the back (his version didn't have it; he asked for it on 26 Nov).
- **Chef sheet for the kitchen** (15:34): "a chef's menu version ... with the numbers as shown on the menu board ... very plain white background ... A3, one sheet ... the back of the fridge ... only Persian with the numbers, the name, the ingredients ... black on white", and "make sure it is the exact same ... all synced ... not making up anything". Built from the list by `tools/chef-sheet.py`, word for word; `tools/menu-check.py` checks it like the other outputs. No prices (kitchen), Fries' M / L from the list. 17:00: "add colours ... around 3 colours so they can differentiate things easier", "font make thick": red = numbers and section bars, black = names (heaviest), blue = ingredients (bold), on white. Kitchen-sheet practice: number, name, what goes in, black on white, laminated; type sized for reading at 1-2 m (ingredients 13 pt, names 17 pt).
- **A4: the same palette** ("the actual menu give it same colour palette"): orange page, black ink, black heading bars and number tags. One palette file: `tools/print_palette.py`. Words unchanged.

## Ryan's decisions, 30 Nov 2026
- **Printed A4 (and the leaflet, same palette):** "make the text a bit thicker", "when it's printed it doesn't look brown", "a brighter background, a bit more contrasty", ingredients "ever so slightly smaller", names in Persian and English "a bit thicker". `tools/print_palette.py`: orange #FFA024 (was #F07C1A), all text pure black (the Persian and ingredients were dark brown); A4 ingredients 9 px (were 9.5 px). 16:18-16:19: "even thicker the actual product names", "Farsi needs to be BOLD AS HELL too": product names in the heaviest weight (900) with a thin outline on top, English and Persian (Persian the thicker outline), the sauces the same, the Persian headings 900, the Persian ingredients bold.

## Ryan's decisions, 29 Nov 2026 (opening day)
- **Ingredients, 16:29** (Ryan: "make sure this is updated everywhere"): **14** Royal Zapata Sandwich and **15** Giant Ajdar Zapata **+ lettuce**; **20** Royal Zapata Burger **no pickles**; **21** Giant Zapata Burger **no pickles, + lettuce** (its pickle sauce stays); **35** Ajdar Hot Dog **+ tomato and lettuce**. English and Persian, in the list, so on the TVs, the A4, the chef sheet and the phone menu at once (the leaflet has no ingredients). `menu-check.py --diff` showed exactly these 10 lines; every output checked against the list.
- **Leaflet, new layout** (22:42, in Persian: "page one only the logo, the Zapata photo, the phone and address, and our offer; page two the menu with the related photos"): front = logo, Ryan's photo, the loyalty-card offer, address and phone; back = the whole menu in two columns (split as on the TVs), each section with the photo the TV board shows for it. "Grand Opening" and the featured Chicken Shawarma are gone from it.
- **Persian ingredients on the TVs too** (16:09: "update the menu board to have Persian ingredients there as well"): `DESC_FA = True`. Text scale 0.65 on both TVs (0.766 before), the left TV's columns widened to 1400 so it stays as big as it can, the allergy notice's title a little smaller so it fits the side column. `tools/menu-check.py` now checks the Persian ingredients on the TVs too. To take them off again: `DESC_FA = False`, rebuild.

## Mama's sheet, 26 Nov 2026 15:17 (two handwritten pages, read out by Ryan; live the same afternoon)
- 3 Fries: **M £2.99 / L £4.99** (was one size £2.99).
- 14 Royal Zapata Sandwich and 15 Giant Ajdar Zapata: **+ tomato**.
- 18 Chicken Fillet Burger **£7.50** (was £9.50); 19 Zapata Fillet Chicken Burger **£9.50** (was Claude's placeholder £11.50).
- 22-25 doner baguettes: **+ lettuce**. 24 Mixed Doner **£12.50** (was £17.50); 25 Giant Zapata Doner **£17.50** (was £12.50), **+ cheese, + red cabbage**.
- Platters 26-28: **one size, "with chips & salad"** (M/L gone): 26 **£10.50**, 27 **£9.50**, 28 **£10.50**.
- Shawarma 29 **£6.99**, 30 **£5.99**, 31 **£6.99**; "with garlic **and** chilli sauce" (was "or").
- **No placeholder prices left**: every price is Mama's.
- 16:04 (Ryan): **24 Mixed Doner £11.50** (Mama's sheet had £12.50).
- 16:05: the leaflet's offer is **the shop's loyalty card, word for word** (Ryan's photo): "LOYALTY CARD · DAILY REWARDS / £10 = 1 STAMP · £20+ = 2 STAMPS · ONE ORDER PER DAY / 5 STAMPS · 1 FREE SHAWARMA" (`OFFER` in `tools/leaflet.py`).

## The menu on 26 Nov 2026, after Mama's sheet (snapshot, before 13 Dec: see that day's decisions above; if this and `tools/make-menu.py` ever differ, the list wins)
- **Starters & Sides**: 1 Chicken Wings · 5 pcs £5.49 · 2 Chicken Wings · 8 pcs £7.99 · 3 Fries M £2.99 / L £4.99 · 4 Cheesy Fries £3.99 · 5 Peri Peri Fries £3.49 · 6 Zapata Loaded Fries £7.99 · 7 Chicken Nuggets £4.99 · 8 Mexican Corn Cup £8.99 · 10 Coleslaw £3.99
- **Sandwiches**: 11 Beef Salami Sandwich £13.00 · 12 Chicken Salami Sandwich £12.00 · 13 Mixed Salami Sandwich £12.50 · 14 Royal Zapata Sandwich £21.50 · 15 Giant Ajdar Zapata £22.50
- **Burgers**: 16 Classic Burger £9.50 · 17 Double Cheeseburger £11.50 · 18 Chicken Fillet Burger £7.50 · 19 Zapata Fillet Chicken Burger £9.50 · 20 Royal Zapata Burger £13.50 · 21 Giant Zapata Burger £18.50
- **Doner Baguettes**: 22 Lamb Doner £11.50 · 23 Chicken Doner £10.50 · 24 Mixed Doner £11.50 · 25 Giant Zapata Doner £17.50
- **Doner Platters**: 26 Lamb Doner Platter £10.50 · 27 Chicken Doner Platter £9.50 · 28 Mixed Doner Platter £10.50
- **Shawarma**: 29 Lamb Shawarma £6.99 · 30 Chicken Shawarma £5.99 · 31 Mixed Shawarma £6.99
- **Hot Dogs**: 32 Hot Dog £9.50 · 33 Zapata Hot Dog £11.50 · 34 Doner Hot Dog £14.50 · 35 Ajdar Hot Dog £15.50 · 36 Sosis Bandari £9.50
- **Sauces**: Zapata Special Sauce, Garlic, Garlic & Dill, Spicy Chilli, Ketchup, Mayo, BBQ
- **Drinks**: 37 Coca-Cola £1.50 · 38 Diet Coke £1.50 · 39 Fanta £1.50 · 40 7UP £1.50 · 41 Ayran £2.00 · 42 Still Water £1.50 · 43 Sparkling Water £2.00 · 44 Istak £1.50

## Open (ask Ryan / Mama)
- [ ] Ryan: keep the loyalty card on the leaflet? (Not on his 27 Nov version; kept, as he asked on 26 Nov.)
- [ ] Ryan: TVs stay yellow? (27 Nov "same colour palette" was read as the A4.)
- [ ] Mama to check Claude's Persian: سس باربیکیو (BBQ), فیله برگر مرغ زاپاتا (19); 13 Dec: ویژه‌های زاپاتا (Zapata Specials), سس تریاکی عسلی (Honey Teriyaki), چیپس پارمزان (5 Parmesan Fries), چیپس با پنیر موتزارلا (4's ingredients).
- [ ] A photo for Zapata Specials on the orange leaflet (none yet).
- [ ] Ryan: should Pickle Sauce also be in the sauce list? (His photo stopped at BBQ.)

## A big menu update, step by step (Ryan, 26 Nov 2026: "I'm going to give you sheets and everything, and once we've confirmed it, update it with everything")
1. **Read Ryan's sheets** (photos, Excel, Google Sheets, PDFs) and write every change into `tools/make-menu.py`: names, Persian, prices, ingredients (English and Persian), sauces, drinks, new or removed items and sections. Prices only from Ryan or Mama, never guessed.
2. **Confirm before building:** `python3 tools/menu-check.py --diff` lists every change against the live menu (origin/main). Send Ryan that list in plain words and wait for his yes. Anything unclear on a sheet: ask, don't guess.
3. **Build and check everything:** `bash tools/build-all.sh` (about 10 minutes): printed and phone menu, TV panels, the A4 and its PDF (`menu/Ajdar_Zapata_A4_Double_Sided.pdf`), `tools/menu-check.py` (every output word for word against the list), the TV pictures, `tools/check.cjs`. `--quick` skips the TV pictures to look at the A4 and panels first.
4. **If a section is added or renamed:** `KEY`, `WIDTH`, `HALVES` in `tools/make-sections.py` (which TV it goes on), the A4's column lists in `tools/a4-menu.py` (`cols([...], [...])`), the picture labels ("Burgers, 16 to 21") in `site/monitor-1/index.html` and `site/monitor-2/index.html`, and the phone page's `site/menu/index.html` if the printed menu's page count changes. `menu-check.py` flags all of these.
5. **Look at it:** open the A4 PDF and the TV pages (`/monitor-1/?half=1&preview`, `?half=2`) and check nothing runs off or overlaps; if the A4 front overflows, lower `K1` in `tools/a4-menu.py`.
6. **Send Ryan** the A4 PDF and a picture of each TV; publish `menu/a4/Main.dc.html` and `Back.dc.html` to the A4 artifact.
7. **Live and handoff:** commit with what and why, push to `main` (that puts it on the shop TVs), check Netlify's current deploy is that commit, then update this file: the decisions, the menu snapshot, what's open.

## The black leaflet (4 Dec 2026)
Ryan sent his own A4 cover (`menu/Ajdar_Zapata_Menu_Cover.pdf`: black, orange western frame, "AJDAR ZAPATA", the sombrero man, MENU, giant doner, giant burger, Mexican corn, the address). The day went: 15:59 "put that on a5 leaflet the stamp adverts the phone number next page is menu with this design" (2 sides, the menu without ingredients, `b17ba4a`); 17:17 ingredients in English and Persian, a bigger, more personal stamp that contrasts, bigger photos: that can't fit one A5 side, so he chose an 8-page A5 booklet (`e58a0e3`), 17:37 with the loyalty card on the cover instead of a page of its own (`8c21841`); **18:13 "One a5 2 pages the stamp bigger just add the ingredient English", "Only 2 pages"**: this.
- **Front:** his cover's own frame with his picture inside it at 79% (all of it: title, sombrero man, MENU, giant doner, giant burger, Mexican corn; `L.inside()` cuts it out of the frame and fades its edges, not into the corn's label), and under it **the shop's loyalty card word for word, big** (the orange leaflet's `OFFER`): "AJDAR ZAPATA / LOYALTY CARD / DAILY REWARDS", five large stamp circles and an arrow to a shawarma, "5 STAMPS ◆ 1 FREE SHAWARMA", orange "£10 = 1 STAMP" and "£20+ = 2 STAMPS", "ONE ORDER PER DAY". Then his address line with **020 8259 4026 added** (retyped: "864 HIGH ROAD, LONDON N12 9RH · 020 8259 4026").
- **Back:** every item with its number, name, Persian name, price and **the ingredients in English only** (Ryan: "just add the ingredient English"); no allergy notice (as the leaflet). The food in two columns, starters, sandwiches, burgers | doner, platters, shawarma, hot dogs (the TVs' split leaves one column far longer once the ingredients are in), then sauces and drinks side by side underneath. No photos: there's no room without making the text smaller. The cover's own frame would take a quarter of the page, so the back has a thin frame in its orange with its diamonds, 4 mm in from the edge so a printer doesn't cut it. Text size 0.86 (names about 7.5pt, ingredients about 6pt).
- **Code:** `tools/alt_look.py` (the cover's colours, picture, frame and label, the picture inside the frame alone, and `impose`, unused now, for printing A5 on A4; the frame's cut lines and the corner boxes are measured on this cover, so a new cover means measuring again), `tools/alt-leaflet.py`, `tools/alt-pdf.cjs`. `tools/menu-check.py` checks it word for word (items, the English ingredients and no Persian ones, sauces, drinks, the card's words and the address and phone on the front, no allergy notice; it caught a changed ingredient, price, card word and a Persian ingredient when tried); `tools/build-all.sh` rebuilds it with the others.
- **Fonts:** Rye (labels), Roboto Slab, Barlow, Barlow Condensed ExtraBold/Black, Vazirmatn. In a sandbox also `npm i @fontsource/rye @fontsource/roboto-slab` and convert as below; Barlow Condensed's heavy weights from those files are families of their own ("Barlow Condensed ExtraBold", "... Black"), which the leaflet names first so the PDF gets the real weights.

## Building in a Claude sandbox (26 Nov 2026)
Google Fonts is blocked there, so the panels fall back to local fonts. Install them first or the Persian comes out thin: `npm i @fontsource/bebas-neue @fontsource/barlow-semi-condensed @fontsource/vazirmatn @fontsource/barlow-condensed @fontsource/barlow` (the last two for the A4 PDF), convert the woff2 files to ttf into `~/.fonts` with fontTools (Vazirmatn: the **arabic** subset only, no latin files, or Chrome picks the wrong weight), `fc-cache -f`. Checked 26 Nov: the panels then match the 24 Nov ones.

## Which TV shows which half: how it stays locked in (27 Nov - 3 Dec 2026)
Ryan, 27 Nov 13:43, with a photo of both TVs showing the whole menu: "fix these monitors ASAP, see which ones they are, make sure they're always going to be constantly updated to the newest version ... develop a system to make sure it's locked in." Opening: 29 Nov.
- **Now (3 Dec 2026 11:57): both TVs run the current TV page, each on its own half, by themselves.** They were restarted (switched off and on) and each came back on its half from the `az_tv` cookie the bridge below had given it, with no remote: **left TV `coi4tf7ymx7i2ju2` (m=1), right TV `5nrpd98vmx7i2lfn` (m=2)**, both pictures current, keep-awake video playing. Their IDs are in `site/tv/show.json` `"screens"` as well (`tools/tv-stills.cjs` keeps them). From now on each TV updates itself: new pictures within 30 s of a push going live, the page itself when it changes, and a reload or restart keeps its half (address `/tv1` / `/tv2`, its memory, the cookie, its ID in `"screens"`).
- **The bridge is gone** (`netlify/edge-functions/tv-old.js`, 24 Nov - 3 Dec, removed once no TV asked for show.json without `p=`: the last at 11:49): Netlify is just the host again. What it did: the two TVs ran the page they had opened on 24 Nov 16:16 (`e28571b`: no ID, couldn't be reloaded from here, showed show.json's "all"), so it told them apart by when each request arrived (each TV's timer ran ~95 ppm fast, a drifting straight line per TV, refitted 30 Nov), by their clock readings and, on 3 Dec, by the cookie it had set, and handed each its half. Left TV = the one opened at 16:16:19 (`o=1795536979`), right = 16:16:18 (`o=1795536978`), from Ryan's 24 Nov "right becomes left". Its code and tests are in git history (commit `679a748`) if a TV ever runs an old page again.
- 2 Dec 15:21 - 3 Dec 11:57 the right TV was silent (switched off or offline; no goodbye report), the left TV fine.
- **If a TV ever shows the whole menu** (its browser lost its memory and cookie): it shows a small code at the bottom, "TV ABCD" (the start of its ID). A photo is enough: put its ID (from its `/tv/ping.txt?id=` reports) in `site/tv/show.json` `"screens"` and push; it takes its half within 30 s and remembers. Or press **1** / **2** on that TV's remote. Or set its start page to `/tv1` / `/tv2`.
- **How they are, any time:** Netlify's request log (kept 24 h): `/tv/ping.txt` every 10 s to 2 min from each TV: `id`, `m` (its half), `o` (when it opened), `s` (seconds open), `v` (the keep-awake video), `pic` (the picture on the screen; it should match show.json's `tv1x`/`tv2x` in the Christmas season, `tv1`/`tv2` otherwise).

## Keep the TVs on (Ryan, once per TV, in the TV's own settings)
- [ ] Start page of the TV's browser: **ajdarzapata.co.uk/tv1** on the left TV, **ajdarzapata.co.uk/tv2** on the right TV.
- [ ] The TV starts in that browser when it is switched on (start-up source / boot app).
- [ ] Switch **off**: screensaver, sleep timer, auto power-off, no-signal power-off, eco / energy saving, automatic source switching, USB auto-play. Take the USB sticks out.
- [ ] Power on after a power cut ("power on state": on / last state).
- [ ] Plug the TVs into the wall, not a timer strip.
- [ ] Send Claude the TV's make and model (label on the back, or Settings → About), so the exact menu names can be checked.

## Waiting on Ryan (TVs)
- [ ] The checklist above, then "they're on".
- [ ] The card change: Netlify → team ryanrcm → Usage & billing → Billing details → Payment information → Change payment method (the card owner types it in).

**Paste-in for the next session:** "Read CLAUDE.md and HANDOFF.md in ryanRCM/Ajdar-Zapata. The menu is tools/make-menu.py; for a big update follow 'A big menu update, step by step': menu-check --diff for my yes, then build-all, then push."
