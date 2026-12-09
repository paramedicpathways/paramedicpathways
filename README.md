# Paramedic Pathways

Source for [paramedicpathways.net](https://paramedicpathways.net): an independent guide to registering, training and working as a paramedic in the UK, Ireland, Australia, New Zealand, Canada and the US.

Static site, served by GitHub Pages. Information is dated and sourced, and rechecked every two weeks.

## Maintenance checklist (every 1st and 15th)

- Check every external link; replace dead ones with the official page.
- Jobs: remove closed adverts, add new ones. Put a closing date in `data-closes="YYYY-MM-DD"` when the advert gives one; the page hides expired adverts and flags those closing within 30 days.
- Re-verify the figures in each country page's **Costs and time** table (`#costs`), the compare page's **Visa cost and time** and **Overseas route and cost** rows, and the FAQ. Most fees change in April (UK, NZ), on 1 July (Australia) or when IRCC announces (Canada). Update the "Checked" stamp when you do.
- UK English throughout.
- After any page edit, run `python3 tools/build_search_index.py` so site search stays current, and add new pages to `sitemap.xml`.
- Contact forms are deliberately removed for now. Visitor statistics: GoatCounter (no cookies), dashboard at paramedicpathways.goatcounter.com.
