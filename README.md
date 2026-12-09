# Paramedic Pathways

Source for [paramedicpathways.net](https://paramedicpathways.net): an independent guide to registering, training and working as a paramedic in the UK, Ireland, Australia, New Zealand, Canada and the US.

Static site, served by GitHub Pages. Information is dated and sourced, and rechecked every two weeks.

## Maintenance checklist (every 1st and 15th)

- Check every external link; replace dead ones with the official page.
- Jobs: an **advert** card is only for a real vacancy with a closing date (e.g. a Band 6 post open for a month). Rolling or continual recruitment (registers of interest, talent pools, "open until filled", "email us your CV") goes in the **Employers** section as one link to that employer's careers page. Remove closed adverts, add new ones.
- University teaching: list individual paramedic lecturer/educator posts at universities only (not private training companies) with data-sector="university", mainly UK, Ireland, Australia and NZ. Sources: jobs.ac.uk, Council of Deans of Health job board, university careers pages, Times Higher Education unijobs. Put a closing date in `data-closes="YYYY-MM-DD"` when the advert gives one; the page hides expired adverts and flags those closing within 30 days.
- Re-verify the figures in each country page's **Costs and time** table (`#costs`), the compare page's **Visa cost and time** and **Overseas route and cost** rows, and the FAQ. Most fees change in April (UK, NZ), on 1 July (Australia) or when IRCC announces (Canada). Update the "Checked" stamp when you do.
- UK English throughout.
- After any page edit, run `python3 tools/build_search_index.py` so site search stays current, and add new pages to `sitemap.xml`.
- Contact forms are deliberately removed for now. Visitor statistics: GoatCounter (no cookies), dashboard at paramedicpathways.goatcounter.com.
