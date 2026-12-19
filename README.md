# Paramedic Pathways

Source for [paramedicpathways.net](https://paramedicpathways.net): an independent guide to registering, training and working as a paramedic in the UK, Ireland, Australia, New Zealand, Canada and the US.

Static site, served by GitHub Pages. Information is sourced and rechecked every two weeks. The only check date on the site is the home page line "Last checked <Month Year>"; run `python3 tools/stamp.py` during each check so it rolls over to the current month. Do not add per-section "Checked" stamps.

## Maintenance checklist (every 1st and 15th)

- Check every external link; replace dead ones with the official page.
- Jobs: the page has four sections. **Open adverts** (`#open-adverts`, data-kind="advert") is only for a real vacancy with a closing date (e.g. a Band 6 post open for a month), set in `data-closes="YYYY-MM-DD"`; the page sorts by closing date and hides expired adverts. **Rolling recruitment** (`#rolling`, data-kind="employer", kindtag "Rolling", jfacts "Closes Rolling recruitment") is for a specific role recruited continuously: registers of interest, talent pools, "open until filled", "email us your CV". **Employer careers pages** (`#careers`, data-kind="employer", kindtag "Careers page") is one row per employer with no specific role. **Job boards, unions and associations** (`#boards`, data-kind="resource"). Keep each section sorted by country (UK, NZ, AU, IE, CA, US) then name. Descriptions state facts only: no "at last check" notes.
- University teaching: list individual paramedic lecturer/educator posts at universities only (not private training companies) with data-sector="university", mainly UK, Ireland, Australia and NZ. Sources: jobs.ac.uk, Council of Deans of Health job board, university careers pages, Times Higher Education unijobs. Put a closing date in `data-closes="YYYY-MM-DD"` when the advert gives one; the page hides expired adverts and flags those closing within 30 days.
- Re-verify the figures in each country page's **Costs and time** table (`#costs`), the compare page's **Visa cost and time** and **Overseas route and cost** rows, and the FAQ. Most fees change in April (UK, NZ), on 1 July (Australia) or when IRCC announces (Canada). 
- `nurses-and-paramedics/` lists nurse roles in ambulance services and dual or conversion routes for each country. It leans on adverts and course pages, so recheck that roles and courses still exist and that the Australian accredited list still shows one nursing double degree.
- UK English throughout.
- After any page edit, run `python3 tools/build_search_index.py` so site search stays current, and add new pages to `sitemap.xml`.
- Contact forms are deliberately removed for now. Visitor statistics: GoatCounter (no cookies), dashboard at paramedicpathways.goatcounter.com.

## Route pages and search markup
- Route guides in `routes/` are generated from the country pages and the compare page. After changing either, run `python3 tools/build_routes.py`, then `python3 tools/build_search_index.py`.
- Structured data (JSON-LD): WebSite on the home page, BreadcrumbList on subpages, FAQPage on `faq/`. Keep the FAQ markup in step if questions change.
- Internal links point to folders (`countries/canada/`, `../../faq/`), never to `index.html`. The search and 404 pages are `noindex` and stay out of the sitemap.
- IndexNow key file sits at the site root (`<key>.txt`). After publishing changes, ping `https://api.indexnow.org/indexnow` with the changed URLs.
- Job adverts are deliberately not marked up as JobPosting: Google only accepts it on a page for a single job, not a list linking out to employers.
