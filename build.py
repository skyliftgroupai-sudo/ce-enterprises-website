#!/usr/bin/env python3
"""Static site generator for C.E. Enterprises Indy Roofing Siding & Restoration LLC.
Run: python3 build.py  -> writes ./public
Add blog posts to POSTS (or posts/*.json) and rebuild; feed.xml + sitemap update automatically."""
import os, json, shutil, html, datetime, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pages_seo import PAGES, SERVICE_EXTRA, GC_EXTRA_SECTIONS, GC_EXTRA_FAQS
for _p in PAGES:
    if _p["slug"] == "general-contractor":
        _p["sections"] = _p["sections"] + GC_EXTRA_SECTIONS
        _p["faqs"] = GC_EXTRA_FAQS + _p["faqs"]
        _p["title"] = "General Contractor Indianapolis IN | Remodeling, Room Additions & Roofing | C.E. Enterprises"
        _p["h1"] = "General Contractor in Indianapolis, IN"
from logo_data import LOGO_B64
from favicon_data import FAVICON_ICO, ICON_192, ICON_512, APPLE_180
LOGO = "data:image/png;base64," + LOGO_B64

DOMAIN = os.environ.get("SITE_URL", "https://www.ceenterprisesindy.com").rstrip("/")
BIZ = {
    "name": "C.E. Enterprises Indy Roofing Siding & Restoration LLC",
    "short": "C.E. Enterprises",
    "owner": "Chris Epple",
    "phone": "(317) 402-9681",
    "tel": "+13174029681",
    "email": "epple.chris67@gmail.com",
    "street": "2065 S Kitley Ave",
    "city": "Indianapolis", "state": "IN", "zip": "46203",
    "hours": "Mon–Fri 7:00 AM – 7:00 PM",
    "facebook": "https://www.facebook.com/people/CE-Enterprises/61576991758696/",
    "gmb": "https://share.google/gyH6NSgRT5Bu5YLk9",
}
G = "https://lh3.googleusercontent.com/gps-cs-s/"
P = {  # real photos from the Google Business Profile (owner uploads)
 "showroom": "ANWiy9SSRHVl9BkDz0tS7PHV0gRVWxy-SwauMBIUtvd-dbwIFxYRXYpZ8PSunhRKsZuKUim6peuMtiyIpQqPUj6rTBnPDz1XDyTx4GUjZ2Kw1_IU1f9_4CEcW9v97E95vmyxcQ29-P8bUHe0ctWe",
 "kitchen1": "ANWiy9Sy51mfQVDETSl77bdGI7raczQYAkIA9NZb0SAj7qY6yVfO2RPWpXnvmtv3QQ91cDoz8rk63UEQFx6DoQSc3UaHt0Uvu5O3HJs5BxW-kbtg7489ympg1gPYKHeF-TmQUnGfuzomEq1LT7M",
 "bath_vanity": "ANWiy9TsjkehmMb9CrAf_w6UIks7CTTeJC6fpJRsxxbpnEto2GOvg7CtV79ASfDgwzj6XxfaGuSTxR0DjRvcuFDBKO1-bDRBpNiphXh6Ax1AeBIhaX7NpeAMm5uQYMPxuyofUhA9Wpe412Eql5ur",
 "bath_tub_window": "ANWiy9TZfYKAdHHWCeYMwPf_YbngJP8TQsmD46vmtUCf8QEc0rZ7iuoJFaRvZHC05jDouJngJGjo18eZh3eQFaCoOug5miSLIhex20BmIx86xkTIBVZ7Am8mv5AsybQfTfwYPSCtPf-pofu_HJk",
 "shower_dark": "ANWiy9TTLH_49p-zNTaJ6CKghy-kzEfM22W2hV-q6QpsPEYT2KanjIWVrbTY6Ye659fX_7f1ad1ziu8F8xvucW6YngjotnPrK451Is7MNuZvLIOxiQz1brVZDGLCwpqfAjrj2L3xRYxTvi_AjkJI",
 "tub_free": "ANWiy9QxJepZLteFpjeeOrFuTBt7hm9V2XQZfpcrPBxnkzDiEp6eLtp2I7lMguIHrAaDCH4LOv3wSHI3eJMj-q2A2MrHSQU_kFmGSurYGQ87RZqtHlUVnXeG3sJPRDtT10xrLDVH7aw3lwEj6Oef",
 "exterior_patio": "ANWiy9Q2bGpLbVrRPrMVNOV77VCR46OLR3xS1y3tEw4kURjVpDncnvzNxBLTdaTFvzGblvBFJme5xX73yHR_3o2tcIWomEAPHUqwAfl9Ejuylxj7z7HCV3qEg9nwYmAVkJtIxFxGyrnz",
 "reno_progress": "ANWiy9SgvBvqiYbkp5FUIgkfNWcqjDxAZfcLKB8Ji7-fegIa5LoM7jqFzepmL5bB04U217N1T82Pv4mJwNuTbX6htkeGG9Zp8TjmJzU2qutt-hKvxPA3zwL_KG1Xotrv3LXKckKyAWOu",
 "new_build": "ANWiy9Sn4rSCmWgq2gKILHlkgADTmENgSl3HHIFqXD9xfFPoi8HWfhevtLJY9Wj_hwFKr8JFLz-yKq4aaVKhHINYwpOA6PMkT1G631kiDIAZ6z9Y1-hZpBXLIH6rlyo-JRfvUdDu3vu__K2QdUZk",
 "shower_glass": "ANWiy9TW8ulqCw7RTEovYZJ98PuqQgOj88SN4RbWiYhYBbtTkp_IFeBP_N1fJFQ0YYzLG-EMx2W3jH-IqGUd-k6C96zLooQNzcyz4sSXPZMwDzkL874UnGVIfEnCiBuPnUg5UAP5v_aA29cjmvw",
 "roof_cedar": "ANWiy9TMzdH15Rcaj2TepUCFLXwYC7Xfr8ADXlcQgvvBmi5nYiaGqJ3OzgqWNbC_SMiKC71oUneYjJcadD5wpnZM70-KtwNAtKB5yV9CplsgPrKZclF0yrjuum-0aNorNFql3ers0Ub-qFSuhwtb",
 "addition_wrap": "ANWiy9QE0_BOqM6mm4JJLQo2ewRKzHbdvkU1A1_a1pR_LZJMeHL1xEvAvzK0aLrml-DiUDT7fJFrlcj_ez84GRQP08Rgaqb-c1uDgYNf2PI9X7sR2Fgz7a9Yr6db33kEor4joz_Xz99k",
 "kitchen2": "ANWiy9QxKcgailtMrhVHushvmDWM6FWhJtNwbzAeTr2wI_TqUmI7n0M907i_VCBOw3_mjeamslTKWFJkTK7WJ_2l6NpLfBZ2joYjvhkMft9onS-4La-XmxJR8PxLXMlodJBzwPDKo4_lb3VAYcg",
 "bath_wood": "ANWiy9RbMzYa4DkCosw8v7yZohRF3Gg0loNfJZTIrf0XM6wVP8m-C_nmHBuqfcr0L852220oQlSXjJC5bgpl0dmnkORoE5lf5ogRfuHN4LJt8kaKzlJMdname9AVUXeoJ7zcDDWeOlspHdTdFw8q",
 "roof_slate": "ANWiy9T-w3Q5EurDxPaeEpvq4ziweseKehR1ZaChqZGjRtZfVYFINHAQDF0eFQb2Di7Ccm1Buviic57lA8prV6mBDpppxbap3_o700x2dIrQeQaZhI5MQYIKOjf0P7mER4jjDgawz_GLsP7ZtSbZ",
 "bath_lit": "ANWiy9TDi7yCI-Grsc4c6X1Xr2mmDFh174IODAz6sq5waI6zDq6-ByMIISH5si-J3Hdyxb4r1QpwzG25Vu98l3SNLvVuA1N6MRwJx2wWoSwcWyf9imoaMUZqIOEz2PMFe6yGIj1uMpAzHHrOGPI",
 "bath_marble": "ANWiy9QoBJpBZOIQwut74_aquFq5A1a2yENrgKI6v03JDNrQFEymzFegjRTPKMP2PKy36aGKdoNVLKYzfYce3wstFC3jddUO7YyKhVBHHU3-ch9KGMn0-4TwiLu6DryWBtR6OhSbCX44PXpP16Y",
 "bath_white": "ANWiy9QHUECSa_oQW5V-6op6ZM53ymcFR84ZFjUprwrSqUAwRHpuID22hNYNqzhsCue0gfvETCPbRCTvu19JQ5RoWjTSR3mGo3fllbJhw1dFr_hHp9s9C_XBgvXR71ysZihOQuw16QF6SRlZG_o",
 "framing": "ANWiy9Tccfz2g9dzfWmS2QrNgeDl3EBVvVlTW_LPrGl8jn3gojBKikE-rcJvBJWipTQYutFafTsl6I4Ya5hRV0kcNknWa15oDjSwjSB5S0VKJFin9LG_VAl52BGBZELKaF9w7o0PA0e6Ow",
}
PHOTO_FILE = {  # self-hosted copies of the Google Business Profile photos (photos/ folder)
 "showroom":"showroom","kitchen1":"kitchen-white","bath_vanity":"bath-double-vanity","bath_tub_window":"bath-tub-window",
 "shower_dark":"shower-dark-tile","tub_free":"tub-freestanding","exterior_patio":"exterior-patio","reno_progress":"renovation-progress",
 "new_build":"home-exterior-deck","shower_glass":"shower-glass-led","roof_cedar":"roofers-on-roof","addition_wrap":"exterior-deck-ramp",
 "kitchen2":"kitchen-island","bath_wood":"bath-dark-wall","roof_slate":"roofers-on-roof","bath_lit":"bath-tall-windows",
 "bath_marble":"walk-in-closet","bath_white":"bath-tub-window","framing":"addition-framing"}
PHOTO_FILE.update({"addition_wrap":"addition-sheathing",  # Chris's own job photos
 "siding_gray":"siding-gray-install","siding_wrap":"siding-replacement-housewrap","siding_crew":"siding-housewrap-crew",
 "siding_ladders":"siding-install-ladders","siding_porch":"siding-porch-housewrap",
 "add_before":"addition-before","add_before2":"addition-before-2","add_sheath2":"addition-sheathing-2",
 "add_done":"addition-finished","add_done2":"addition-finished-2","add_int":"addition-interior","add_int2":"addition-interior-2",
 "deck":"deck-restored","deck2":"deck-restored-2","deck_stain":"deck-staining","deck3":"deck-restored-3","deck_steps":"deck-steps","deck4":"deck-restored-4"})
def img(k, w=1400): return f"/photos/{PHOTO_FILE[k]}.jpg"
def imgabs(k, w=1200): return f"{DOMAIN}/photos/{PHOTO_FILE[k]}.jpg"
e = html.escape

CITIES = [
 {"slug":"indianapolis","name":"Indianapolis","county":"Marion County","zips":"46201, 46203, 46205, 46219, 46220, 46227, 46237","near":["Fountain Square","Garfield Park","Irvington","Beech Grove","Southport","Broad Ripple"],
  "note":"Our shop is on S Kitley Ave in Indianapolis, so most of the city is a short drive for the crew and for Chris."},
 {"slug":"greenwood","name":"Greenwood","county":"Johnson County","zips":"46142, 46143","near":["Center Grove","Bargersville","Whiteland","New Whiteland","Southport","Franklin Township"],
  "note":"Greenwood homeowners get the same crew and the same owner on site, a short drive down I-65 from our Indianapolis shop."},
 {"slug":"westfield","name":"Westfield","county":"Hamilton County","zips":"46074","near":["Carmel","Noblesville","Zionsville","Sheridan","Fishers"],
  "note":"From newer subdivisions to established neighborhoods, Westfield homeowners call us for roof, siding and addition work."},
 {"slug":"noblesville","name":"Noblesville","county":"Hamilton County","zips":"46060, 46062","near":["Fishers","Westfield","Cicero","Carmel","Arcadia"],
  "note":"We serve Noblesville and the rest of Hamilton County with roofing, siding and remodeling for homes and commercial buildings."},
 {"slug":"avon","name":"Avon","county":"Hendricks County","zips":"46123","near":["Plainfield","Brownsburg","Danville","Speedway","Clermont"],
  "note":"West of the city in Hendricks County, Avon homeowners call us for storm repairs, re-roofs, siding and room additions."},
 {"slug":"beech-grove","name":"Beech Grove","county":"Marion County","zips":"46107","near":["Southport","University Heights","Garfield Park","Fountain Square","Indianapolis southeast side"],
  "note":"Beech Grove is close to our shop on the southeast side of Indianapolis, so we can be there quickly for leaks, storm damage and estimates."},
 {"slug":"zionsville","name":"Zionsville","county":"Boone County","zips":"46077","near":["Carmel","Whitestown","Westfield","Traders Point","Lebanon"],
  "note":"Northwest of the city in Boone County, Zionsville homeowners call us for roof repair, roof replacement, siding and additions."},
]

SERVICES = [
 {"slug":"roofing","nav":"Roofing","h1":"Roofing Contractor in Indianapolis, IN","kw":"roofing contractor","photo":"roof_cedar",
  "title":"Roofing Contractor Indianapolis IN | Roof Repair & Replacement | C.E. Enterprises",
  "desc":"Residential & commercial roofing in Indianapolis, Greenwood, Westfield, Noblesville & Avon. Roof repair, replacement, inspections, storm damage. Call (317) 402-9681.",
  "intro":"Roof repair, roof replacement and new roof installation for homes and commercial buildings across the Indianapolis metro. Chris Epple and his crew handle every part of the job — inspection, tear-off, installation and clean-up — and you deal with the owner, not a call center.",
  "subs":[("Roof Inspection","Residential and commercial roof inspections that document what you actually have: shingle condition, flashing, vents, decking soft spots and leak points. You get a straight answer on repair versus replacement."),
          ("Roof Repair","Leaks, missing shingles, failed flashing, chimney and skylight leaks. Our reviews mention flashing fixes and leak calls specifically — small jobs get the same care as big ones."),
          ("Roof Replacement & Re-Roofing","Full tear-off and replacement or re-roofing when the deck is sound. We walk you through materials, ventilation and timeline before work starts."),
          ("Storm Damage & Emergency Roofing","Wind, hail and fallen-limb damage. We tarp and secure the roof fast, then document the damage so you have what you need for your insurance conversation."),
          ("Shingle Roofs","Architectural asphalt shingle roofs for residential and light commercial buildings — the most common roof in central Indiana."),
          ("Metal Roofs","Standing seam and exposed-fastener metal roofing for homes, garages, barns and commercial buildings."),
          ("Rubber (EPDM) & Flat Roofs","Rubber roof repair and replacement for low-slope and flat roofs on additions, porches and commercial buildings."),
          ("Tile & Specialty Roofs","Tile, slate, cedar and specialty roofing — including copper and detail work on historic homes.")],
 },
 {"slug":"siding","nav":"Siding","h1":"Siding Company & Siding Installation in Indianapolis","kw":"siding contractor","photo":"siding_gray",
  "title":"Siding Company & Siding Installation Indianapolis IN | C.E. Enterprises",
  "desc":"Siding installation, replacement and repair in Indianapolis and surrounding cities. Residential & commercial. Owner-operated. Call (317) 402-9681 for a free estimate.",
  "intro":"New siding protects the house and changes how it looks from the street. We install and replace siding on homes, additions and commercial buildings, and we pair it with roofing so the whole exterior is weather-tight at once.",
  "subs":[("Siding Installation","New siding on new construction, home additions and full exterior makeovers."),
          ("Siding Replacement","Tear-off of failing, faded or storm-damaged siding, inspection of the sheathing and house wrap underneath, then new siding and trim."),
          ("Siding Repair","Replacing damaged panels and trim after storms, impact or moisture problems."),
          ("Roofing + Siding Packages","One crew, one schedule, one point of contact for the full exterior — the work our name is built on.")],
 },
 {"slug":"home-additions","nav":"Home Additions","h1":"Home Additions & Room Additions in Indianapolis","kw":"home additions","photo":"add_done2",
  "title":"Home Additions Indianapolis IN | Room Addition Contractor | C.E. Enterprises",
  "desc":"Room additions, second stories, bump-outs and garage additions in Indianapolis, Greenwood, Westfield, Noblesville & Avon. Framing to roof to finish. Call (317) 402-9681.",
  "intro":"Need more space without moving? We build room additions from the footings up — framing, roofing, siding and interior finish — so the new space ties into your existing home inside and out. Because roofing and siding are our core trades, the roof line and exterior match the original house.",
  "subs":[("Room Additions","Bedrooms, family rooms, sunrooms and home offices added onto the main floor."),
          ("Primary Suite Additions","A new bedroom and bathroom together — framed, roofed and finished as one project."),
          ("Garage & Bump-Out Additions","Garage additions and smaller bump-outs that add square footage where you need it."),
          ("Addition Roofing","Tying a new roof into an existing one is where additions leak. We frame, flash and shingle the tie-in ourselves.")],
 },
 {"slug":"custom-home-builder","nav":"Custom Homes","h1":"Custom Home Builder in Indianapolis, IN","kw":"custom home builders","photo":"new_build",
  "title":"Custom Home Builders Indianapolis IN | C.E. Enterprises General Contractor",
  "desc":"Custom home building in the Indianapolis metro — framing, roofing, siding and interior finish under one owner-operated general contractor. Call (317) 402-9681.",
  "intro":"We build custom homes as the general contractor from site work through final walkthrough. One owner, one crew, and the same roofing and siding standards we're known for on every exterior.",
  "subs":[("Planning & Budget","We help you turn plans into a realistic scope and schedule before ground is broken."),
          ("Framing & Shell","Framing, sheathing, house wrap, roofing and siding to get the home dried in."),
          ("Interior Finish","Kitchens, baths, flooring and trim — the same crew that does our remodeling work."),
          ("Final Walkthrough","We walk the house with you and close out the punch list before handing over keys.")],
 },
 {"slug":"kitchen-remodeling","nav":"Kitchen Remodeling","h1":"Kitchen Remodeling in Indianapolis, IN","kw":"kitchen remodeling","photo":"kitchen1",
  "title":"Kitchen Remodeling Indianapolis IN | Kitchen Remodel Contractor | C.E. Enterprises",
  "desc":"Kitchen remodels in Indianapolis and surrounding cities — cabinets, countertops, backsplash, flooring and layout changes. Call (317) 402-9681 for a free estimate.",
  "intro":"From cabinet and countertop updates to full layout changes, we remodel kitchens that work the way your family cooks. You'll see real C.E. Enterprises kitchens below — white shaker cabinets, quartz tops, tile backsplash and open layouts.",
  "subs":[("Cabinets & Countertops","New cabinetry, islands and countertop installation."),
          ("Backsplash & Tile","Tile backsplash and accent walls that finish the space."),
          ("Flooring","Durable flooring that runs through the kitchen and adjoining rooms."),
          ("Layout Changes","Opening walls and reworking layouts when the old kitchen just doesn't flow.")],
 },
 {"slug":"bathroom-remodeling","nav":"Bathroom Remodeling","h1":"Bathroom Remodeling in Indianapolis, IN","kw":"bathroom remodeling","photo":"bath_tub_window",
  "title":"Bathroom Remodeling Indianapolis IN | Bathroom Remodel Contractor | C.E. Enterprises",
  "desc":"Bathroom remodels in Indianapolis — walk-in showers, freestanding tubs, double vanities and tile. Owner-operated contractor. Call (317) 402-9681.",
  "intro":"Bathrooms are the room we post most on our Google profile — walk-in glass showers, freestanding tubs, double vanities and floor-to-ceiling tile. Every one is built with proper waterproofing behind the tile, because water problems are what we fix for a living.",
  "subs":[("Walk-In Showers","Frameless glass, tile surrounds, niches and benches."),
          ("Tubs","Freestanding soaking tubs and tub-to-shower conversions."),
          ("Vanities & Lighting","Single and double vanities, mirrors and lighting."),
          ("Tile & Waterproofing","Tile floors and walls over a properly waterproofed substrate.")],
 },
 {"slug":"full-home-renovation","nav":"Full House Renovation","h1":"Full House Renovation in Indianapolis, IN","kw":"home renovation","photo":"showroom",
  "title":"Full House Renovation Indianapolis IN | Whole Home Remodel | C.E. Enterprises",
  "desc":"Whole-house renovations in Indianapolis — roof to basement, inside and out — from one owner-operated general contractor. Call (317) 402-9681.",
  "intro":"Our motto is “from the roof to the street.” For full renovations that means one contractor handling the roof, siding, kitchen, baths, flooring and everything between — residential or commercial.",
  "subs":[("Exterior","Roofing, siding, gutters and water-problem fixes."),
          ("Interior","Kitchens, bathrooms, flooring and open-concept changes."),
          ("Water Problems","Leaks, flashing failures and basement water issues traced to the source and fixed."),
          ("Commercial Buildouts","Renovations for commercial and multi-family properties.")],
 },
]

REVIEWS = [
 ("Donald Armstrong","My roof and siding look brand new, and the attention to detail was impressive. No surprises with pricing."),
 ("Tim Houston","They came out for a roof leak and a basement leak… stopped all my leaks and solved all my issues."),
 ("Nikki Merrick","Helped fix the flashing on my grandparents' house. Gave us a great deal. Straightforward, easy to work with."),
 ("Logan Tarver","Chris and his team are the best roofing contractor in the area. Chris always keeps communication."),
 ("Jeff Asbery","Honest, straightforward, thorough, detailed and a great communicator."),
 ("Leroy Pena","Professional, responsive, and delivered high-quality work on time. Highly recommend."),
]

FAQS = [
 ("What services does C.E. Enterprises offer?","Roofing and siding, home additions, custom home building, kitchen remodeling, bathroom remodeling and full house renovations — for residential and commercial properties."),
 ("What areas do you serve?","We're based at 2065 S Kitley Ave in Indianapolis and serve roughly a 40-mile radius, including Indianapolis, Greenwood, Westfield, Noblesville, Avon, Beech Grove and Zionsville."),
 ("Which local contractors offer free estimates near me?","C.E. Enterprises offers free estimates on roofing, siding, storm and hail damage, home additions and remodeling for homes and businesses within about 40 miles of Indianapolis. Call (317) 402-9681 or send the form on this page."),
 ("How do I choose the best roofing company in Indianapolis?","Look for a local address you can visit, strong recent reviews, and a written contract that includes everything Indiana Code 24-5-11-10 requires: a description of the work, start and finish dates, price and the contractor's contact details. Avoid anyone who offers to pay your insurance deductible, which Indiana law prohibits. C.E. Enterprises is based in Indianapolis, BBB Accredited since 2019 and rated 4.8 stars on Google."),
 ("Do you handle storm damage and emergency roof repairs?","Yes. Call (317) 402-9681. We secure the roof first, then document the damage so you have photos and a written scope for your insurance conversation."),
 ("Who will I be working with?","C.E. Enterprises is owner-operated. Owner Chris Epple is involved in your project from the estimate to the final walkthrough."),
 ("Are you BBB accredited?","Yes — C.E. Enterprises has been BBB Accredited since December 2019."),
 ("How do I get an estimate?","Call (317) 402-9681, email epple.chris67@gmail.com, or send the form on this page. Estimates are free."),
]

POSTS = [
 {"slug":"roof-repair-vs-replacement-indianapolis","date":"2026-10-16",
  "title":"Roof Repair vs. Roof Replacement: How Indianapolis Homeowners Decide",
  "desc":"Not sure whether your roof needs a repair or a full replacement? The signs, the questions to ask, and how Indiana weather factors in — from an Indianapolis roofer.",
  "kw":"roof repair vs replacement","photo":"roof_slate",
  "body":"""
<p>A water stain on the ceiling or a few shingles in the yard after a storm usually leads to one question: can this be fixed, or does the whole roof need to go? The honest answer depends on what is actually happening up there — and that's something a proper inspection answers, not a guess from the driveway.</p>
<p>Here is how we walk Indianapolis homeowners through the decision.</p>
<h2>Start with what failed — and why</h2>
<p>Most leaks are not caused by the whole roof wearing out at once. They come from one weak point: flashing around a chimney or skylight, a cracked pipe boot, nails backing out, or a section of shingles lifted by wind. If the rest of the roof is in good shape, fixing that weak point is usually the right call.</p>
<p>When we inspect, we look at:</p>
<ul>
<li><strong>Flashing</strong> at chimneys, walls, valleys and skylights — the most common leak source we repair.</li>
<li><strong>Shingle condition</strong> across all slopes, not just the damaged one: granule loss, curling, cracking and brittleness.</li>
<li><strong>Decking</strong> — soft or spongy spots mean water has been getting in for a while.</li>
<li><strong>Ventilation</strong> — poor attic ventilation shortens roof life and can cause ice dams in an Indiana winter.</li>
<li><strong>The attic side</strong> — staining, mold or daylight through the boards tell you more than the shingles do.</li>
</ul>
<h2>When a repair makes sense</h2>
<ul>
<li>The damage is limited to one area — a few missing shingles, one bad flashing detail, a single failed vent boot.</li>
<li>The rest of the roof still has good granule coverage and lies flat.</li>
<li>The decking underneath is solid.</li>
<li>The roof has a reasonable amount of life left in it.</li>
</ul>
<p>A good repair should blend in and stop the water. One of our customers put it simply after we fixed the flashing on her grandparents' house: straightforward, easy to work with, and the problem was solved.</p>
<h2>When replacement is the smarter money</h2>
<ul>
<li><strong>Problems are showing up in several places</strong> instead of one.</li>
<li><strong>Shingles are curling, cracking or bald</strong> across most of the roof.</li>
<li><strong>You've already repaired it more than once</strong> in the last few years and it keeps coming back.</li>
<li><strong>The decking is soft</strong> in multiple spots.</li>
<li><strong>Storm damage is widespread</strong> across slopes — common after a major hail or wind event in central Indiana.</li>
</ul>
<p>At that point, repeated repairs tend to cost more over time than a new roof would, and you still have an old roof.</p>
<h2>How Indiana weather changes the math</h2>
<p>Central Indiana roofs deal with summer heat, spring wind and hail storms, and winters that freeze and thaw over and over. That freeze-thaw cycle is hard on a roof that is already letting a little water in: moisture gets under shingles and around flashing, freezes, expands, and makes the gap bigger. A small leak in October can be a much bigger problem by March.</p>
<p>That's why we recommend getting a questionable roof looked at in the fall, before winter, or soon after any major storm.</p>
<h2>What about insurance?</h2>
<p>If the damage came from a storm, your homeowner's policy may cover some or all of it, depending on your coverage. We don't make promises about what your insurer will pay — but we do document the damage with photos and a written scope so you have clear information for your adjuster.</p>
<h2>Questions to ask any roofer</h2>
<ul>
<li>Did you go on the roof and in the attic, or just look from the ground?</li>
<li>Can you show me photos of the damage?</li>
<li>Is this repairable, and how long should the repair last?</li>
<li>If you recommend replacement, what specifically makes a repair the wrong choice?</li>
<li>Who will be on site, and who do I call with questions?</li>
</ul>
<h2>Get a straight answer on your roof</h2>
<p>C.E. Enterprises is an owner-operated roofing, siding and remodeling contractor based in Indianapolis and BBB Accredited since 2019. Owner Chris Epple will tell you whether your roof needs a repair or a replacement — and why. We serve Indianapolis, Greenwood, Westfield, Noblesville, Avon and the surrounding area for residential and commercial roofs.</p>
<p><strong>Call <a href="tel:+13174029681">(317) 402-9681</a></strong> or <a href="/#quote">request a free roof inspection</a>.</p>
<p>Related: <a href="/roofing/">Roofing services</a> · <a href="/siding/">Siding</a> · <a href="/roofing-contractor-indianapolis-in/">Roofing in Indianapolis</a></p>
"""},
]

# ---------------- templates ----------------
CSS = open(os.path.join(os.path.dirname(__file__), "style.css")).read()

def nav():
    svc = "".join(f'<li><a href="/{s["slug"]}/">{s["nav"]}</a></li>' for s in SERVICES)
    ct = "".join(f'<li><a href="/roofing-contractor-{c["slug"]}-in/">{c["name"]}, IN</a></li>' for c in CITIES)
    rf = "".join(f'<li><a href="/{p["slug"]}/">{p["nav"]}</a></li>' for p in PAGES if p["slug"]!="general-contractor")
    svc += '<li><a href="/general-contractor/">General Contractor</a></li>'
    return f'''
<div class="topbar"><div class="wrap">
  <span>BBB Accredited since 2019</span><span class="hide-sm">{BIZ["hours"]}</span>
  <a href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a>
</div></div>
<header class="hdr"><div class="wrap hdr-in">
  <a href="/" class="brand" aria-label="C.E. Enterprises home"><img src="{LOGO}" alt="C.E. Enterprises logo" width="64" height="62"><span><b>C.E. Enterprises</b><small>Roofing · Siding · Restoration</small></span></a>
  <input type="checkbox" id="mt" class="mt"><label for="mt" class="burger" aria-label="Menu"><i></i><i></i><i></i></label>
  <nav class="nav"><ul>
    <li><a href="/">Home</a></li>
    <li class="dd"><a href="/roofing/">Roofing</a><ul><li><a href="/roofing/">All Roofing Services</a></li>{rf}</ul></li>
    <li class="dd"><a href="/#services">Services</a><ul>{svc}</ul></li>
    <li class="dd"><a href="/#areas">Service Areas</a><ul>{ct}</ul></li>
    <li><a href="/#work">Our Work</a></li>
    <li><a href="/blog/">Blog</a></li>
    <li><a href="/#quote" class="btn btn-gold">Free Estimate</a></li>
  </ul></nav>
</div></header>'''

def footer():
    svc = "".join(f'<li><a href="/{s["slug"]}/">{s["nav"]}</a></li>' for s in SERVICES)
    ct = "".join(f'<li><a href="/roofing-contractor-{c["slug"]}-in/">Roofing {c["name"]}</a></li>' for c in CITIES)
    rf = "".join(f'<li><a href="/{p["slug"]}/">{p["nav"]}</a></li>' for p in PAGES if p["slug"]!="general-contractor")
    svc += '<li><a href="/general-contractor/">General Contractor</a></li>'
    y = datetime.date.today().year
    return f'''
<section class="cta-band"><div class="wrap"><h2>From the roof to the street — let's talk.</h2><p>Free estimates for residential and commercial projects across the Indianapolis metro.</p>
<a class="btn btn-gold btn-lg" href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a></div></section>
<footer class="ftr"><div class="wrap fgrid">
 <div><img src="{LOGO}" alt="" width="90" height="88"><p><b>{e(BIZ["name"])}</b><br>{BIZ["street"]}<br>{BIZ["city"]}, {BIZ["state"]} {BIZ["zip"]}</p>
 <p><a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a><br><a href="mailto:{BIZ["email"]}">{BIZ["email"]}</a></p></div>
 <div><h4>Roofing</h4><ul>{rf}</ul></div>
 <div><h4>Services</h4><ul>{svc}</ul></div>
 <div><h4>Service Areas</h4><ul>{ct}</ul></div>
 <div><h4>Hours</h4><p>Monday – Friday<br>7:00 AM – 7:00 PM<br>Saturday & Sunday: Closed</p>
 <p><a href="{BIZ["facebook"]}" rel="noopener" target="_blank">Facebook</a> · <a href="{BIZ["gmb"]}" rel="noopener" target="_blank">Google</a> · <a href="/blog/">Blog</a></p></div>
</div><div class="wrap copy">© {y} {e(BIZ["name"])}. All rights reserved.</div></footer>
<a class="callfab" href="tel:{BIZ["tel"]}" aria-label="Call {BIZ["phone"]}">📞 Call Now</a>'''

def schema_biz():
    return {
     "@context":"https://schema.org","@type":["RoofingContractor","GeneralContractor"],
     "name":BIZ["name"],"url":DOMAIN+"/","telephone":BIZ["tel"],"email":BIZ["email"],
     "image":imgabs("exterior_patio"),"logo":DOMAIN+"/icon-512.png","founder":{"@type":"Person","name":BIZ["owner"]},
     "address":{"@type":"PostalAddress","streetAddress":BIZ["street"],"addressLocality":BIZ["city"],"addressRegion":BIZ["state"],"postalCode":BIZ["zip"],"addressCountry":"US"},
          "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"07:00","closes":"19:00"}],
     "areaServed":[{"@type":"City","name":f'{c["name"]}, IN'} for c in CITIES],
     "sameAs":[BIZ["facebook"]],
    }

def page(path, title, desc, body, extra_schema=None, og_img=None, noindex=False):
    _ghl_count["n"] = 0
    canon = DOMAIN + path
    schemas = [schema_biz()] + (extra_schema or [])
    if path == "/":
        schemas.append({"@context":"https://schema.org","@type":"WebSite","name":"C.E. Enterprises","alternateName":["CE Enterprises Indy", BIZ["name"]],"url":DOMAIN+"/"})
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in schemas)
    doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{'<meta name="robots" content="noindex, follow">' if noindex else ''}
<link rel="canonical" href="{canon}"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{og_img or imgabs('exterior_patio')}"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="C.E. Enterprises Blog" href="/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">{ld}</head><body>{nav()}<main>{body}</main>{footer()}
<script>document.querySelectorAll('.nav a').forEach(a=>a.addEventListener('click',()=>{{document.getElementById('mt').checked=false}}));
</script>
<script src="https://link.msgsndr.com/js/form_embed.js"></script>
</body></html>'''
    out = os.path.join("public", path.strip("/"), "index.html") if path.endswith("/") else os.path.join("public", path.strip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)
    return canon

GHL_FORM_ID = "LyyiM2kDtAghhDY21zJX"
_ghl_count = {"n": 0}
def quote_form(heading="Get Your Free Estimate"):
    # GoHighLevel form "C.E Enterprises Indy" (it brings its own logo + heading). Leads go straight to GHL.
    _ghl_count["n"] += 1
    iid = f"inline-{GHL_FORM_ID}" + ("" if _ghl_count["n"] == 1 else f"-{_ghl_count['n']}")
    return f'''<div class="qform ghl"><iframe src="https://api.leadconnectorhq.com/widget/form/{GHL_FORM_ID}" style="width:100%;height:800px;border:none" id="{iid}" data-layout="{{'id':'INLINE'}}" data-trigger-type="alwaysShow" data-trigger-value="" data-activation-type="alwaysActivated" data-activation-value="" data-deactivation-type="neverDeactivate" data-deactivation-value="" data-form-name="C.E Enterprises Indy" data-height="689" data-layout-iframe-id="{iid}" data-form-id="{GHL_FORM_ID}" data-cookie-consent="true" data-cookie-consent-provider="auto" title="C.E Enterprises Indy"></iframe>
<p class="fine">Prefer to talk? <a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a></p></div>'''

def reviews_html():
    cards = "".join(f'<figure class="rev"><div class="stars">★★★★★</div><blockquote>“{e(t)}”</blockquote><figcaption>— {e(n)}, Google review</figcaption></figure>' for n,t in REVIEWS)
    return f'''<section class="sec alt" id="reviews"><div class="wrap"><p class="eyebrow">4.8 ★ on Google · 15 reviews</p><h2>What Our Customers Say</h2><div class="revs">{cards}</div>
<p class="center"><a class="btn btn-outline" href="{BIZ["gmb"]}" target="_blank" rel="noopener">Read all reviews on Google</a></p></div></section>'''

def faq_html(faqs):
    items = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in faqs)
    sch = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
    return f'<section class="sec" id="faq"><div class="wrap narrow"><h2>Frequently Asked Questions</h2>{items}</div></section>', sch

# ---------------- pages ----------------
def build_home():
    spec = ["Roofing & Siding","Home Additions","Custom Homes","Kitchen Remodeling","Bathroom Remodeling","Full House Renovation"]
    cards = "".join(f'''<a class="card" href="/{s["slug"]}/"><img src="{img(s["photo"],800)}" alt="{e(s["nav"])} by C.E. Enterprises in Indianapolis" loading="lazy"><div><h3>{s["nav"]}</h3><p>{e(s["intro"][:120].rsplit(" ",1)[0])}…</p><span>Learn more →</span></div></a>''' for s in SERVICES)
    gal_keys = ["exterior_patio","kitchen1","shower_glass","roof_slate","bath_wood","add_done","kitchen2","tub_free","siding_gray","bath_lit","deck","add_int"]
    gal = "".join(f'<img src="{img(k,700)}" alt="C.E. Enterprises project photo" loading="lazy">' for k in gal_keys)
    areas = "".join(f'<a href="/roofing-contractor-{c["slug"]}-in/" class="area"><b>{c["name"]}, IN</b><span>Roofing · Siding · Remodeling</span></a>' for c in CITIES)
    faq, fsch = faq_html(FAQS)
    body = f'''
<section class="hero" style="--bg:url('{img("exterior_patio",1800)}')"><div class="wrap hero-in">
 <div class="hero-copy"><p class="eyebrow light">Indianapolis · Greenwood · Westfield · Noblesville · Avon</p>
 <h1>Indianapolis Roofing, Siding &amp; Home Remodeling Contractor</h1>
 <p class="lead">Owner-operated general contractor for residential and commercial properties. Roofs, siding, room additions, custom homes, kitchens and baths — <em>from the roof to the street.</em></p>
 <div class="hero-cta"><a class="btn btn-gold btn-lg" href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a><a class="btn btn-ghost btn-lg" href="#quote">Free Estimate</a></div>
 <ul class="trust"><li>★ 4.8 Google rating</li><li>BBB Accredited since 2019</li><li>Residential &amp; Commercial</li></ul></div>
 {quote_form()}
</div></section>
<section class="strip"><div class="wrap"><h2>Our Team Specializes In</h2><ul>{"".join(f"<li>{x}</li>" for x in spec)}</ul></div></section>
<section class="sec" id="services"><div class="wrap"><p class="eyebrow">What we do</p><h2>Our Services</h2><div class="cards">{cards}</div></div></section>
<section class="sec alt about"><div class="wrap two"><div>
 <p class="eyebrow">About us</p><h2>Owner-Operated. Honest. On Site.</h2>
 <p>C.E. Enterprises Indy Roofing Siding &amp; Restoration LLC is run by owner <b>Chris Epple</b> out of our shop at 2065 S Kitley Ave in Indianapolis. When you call, you talk to the person responsible for your project — and he's the one who shows up to look at it.</p>
 <p>We started with roofs and siding — solving water problems and keeping homes weather-tight — and grew into a full general contractor building room additions, custom homes, kitchens and bathrooms. Customers keep mentioning the same things in their reviews: clear communication, clean job sites and no surprises on price.</p>
 <ul class="checks"><li>BBB Accredited since December 2019</li><li>Residential &amp; commercial work</li><li>Serving a 40-mile radius around Indianapolis</li><li>Free estimates</li></ul>
 <a class="btn btn-green" href="tel:{BIZ["tel"]}">Talk With Chris</a></div>
 <div class="stack"><img src="{img("kitchen2",900)}" alt="Kitchen remodel with island by C.E. Enterprises" loading="lazy"><img src="{img("bath_vanity",700)}" alt="Double vanity bathroom remodel in Indianapolis" loading="lazy"></div></div></section>
<section class="sec additions"><div class="wrap two rev-order"><div>
 <p class="eyebrow">Room additions</p><h2>Home Additions Built From the Ground Up</h2>
 <p>Need more room without moving? We frame, roof, side and finish room additions, primary suites and garage additions so they match your existing home. Roofing is our core trade — so the tie-in between the old roof and the new one, where most additions leak, is done right.</p>
 <a class="btn btn-green" href="/home-additions/">Home Addition Services</a></div>
 <div><img class="tall" src="{img("addition_wrap",1000)}" alt="Room addition sheathed and dried in by C.E. Enterprises" loading="lazy"></div></div>
 <div class="wrap"><figure class="wide-photo"><img src="{img("framing",1600)}" alt="Room addition framing by C.E. Enterprises in Indianapolis" loading="lazy"><figcaption>A C.E. Enterprises room addition in the framing stage.</figcaption></figure></div></section>
<section class="sec alt" id="work"><div class="wrap"><p class="eyebrow">Real projects</p><h2>Our Work</h2><p class="center sub">Every photo here is a C.E. Enterprises job, straight from our Google Business Profile.</p><div class="gallery">{gal}</div></div></section>
{reviews_html()}
<section class="sec" id="guides"><div class="wrap"><p class="eyebrow">Homeowner guides</p><h2>Answers Before You Call</h2><div class="cards">
<a class="card" href="/blog/storm-hail-damage-roof-repair-indianapolis/"><img src="{img("roof_slate",800)}" alt="Hail damage roof repair in Indianapolis" loading="lazy"><div><h3>Hail Damage Roof Repair</h3><p>What hail damage looks like, the first 24 hours and your Indiana insurance rights.</p><span>Read the guide →</span></div></a>
<a class="card" href="/blog/room-additions-indianapolis-costs-types-permits/"><img src="{img("framing",800)}" alt="Room addition framing in Indianapolis" loading="lazy"><div><h3>Room Additions</h3><p>Indianapolis costs by type, permits, timeline and the roof tie-in.</p><span>Read the guide →</span></div></a>
<a class="card" href="/blog/how-to-hire-general-contractor-indianapolis/"><img src="{img("new_build",800)}" alt="General contractor project in Indianapolis" loading="lazy"><div><h3>Hiring a General Contractor</h3><p>Questions to ask, red flags and what Indiana contracts must include.</p><span>Read the guide →</span></div></a>
<a class="card" href="/blog/kitchen-remodeling-indianapolis-cost-timeline/"><img src="{img("kitchen1",800)}" alt="Kitchen remodel in Indianapolis" loading="lazy"><div><h3>Kitchen Remodeling</h3><p>Costs, what adds the most value and how the process works.</p><span>Read the guide →</span></div></a>
</div><p class="center"><a class="btn btn-outline" href="/blog/">All guides</a></p></div></section>
<section class="sec" id="areas"><div class="wrap"><p class="eyebrow">Service areas</p><h2>Serving the Indianapolis Metro — 40-Mile Radius</h2><div class="areas">{areas}</div>
<div class="map"><iframe title="C.E. Enterprises Indy Roofing Siding &amp; Restoration LLC on Google Maps" loading="lazy" src="https://www.google.com/maps?q=C.E.+Enterprises+indy+Roofing+Siding+%26+Restoration+LLC,+2065+S+Kitley+Ave,+Indianapolis,+IN+46203&amp;output=embed"></iframe></div>
<div class="map-cta"><a class="btn btn-green" href="{BIZ["gmb"]}" target="_blank" rel="noopener">View us on Google ★ 4.8</a><a class="btn btn-outline" href="https://www.google.com/maps/dir/?api=1&amp;destination=C.E.+Enterprises+indy+Roofing+Siding+%26+Restoration+LLC,+2065+S+Kitley+Ave,+Indianapolis,+IN+46203" target="_blank" rel="noopener">Get Directions</a></div></div></section>
<section class="sec alt"><div class="wrap two"><div><p class="eyebrow">How it works</p><h2>Booking an Estimate</h2>
<ol class="steps"><li><b>Call or send the form.</b> Tell us what's going on — leak, storm damage, new siding, an addition or a remodel.</li><li><b>On-site visit.</b> Chris comes out, inspects, takes photos and listens to what you want.</li><li><b>Written estimate.</b> Clear scope and price, no pressure.</li><li><b>We build it.</b> One crew, clean site, regular updates through the final walkthrough.</li></ol></div>
<div id="quote" class="qwrap">{quote_form("Request Your Free Estimate")}</div></div></section>
{faq}'''
    page("/", "Roofing & General Contractor Indianapolis | Hail Damage, Room Additions | C.E. Enterprises",
         "Owner-operated roofing and general contractor in Indianapolis: hail damage roof repair, siding, room additions, kitchen & bath remodeling. Greenwood, Westfield, Avon & more.",
         body, [fsch])

SUBLINK = {"Roof Inspection":"roof-inspection","Roof Repair":"roof-repair","Roof Replacement & Re-Roofing":"roof-replacement",
 "Storm Damage & Emergency Roofing":"storm-damage-roof-repair","Shingle Roofs":"shingle-roofing","Metal Roofs":"metal-roofing",
 "Rubber (EPDM) & Flat Roofs":"rubber-roofing","Tile & Specialty Roofs":"tile-roofing"}
def sub_card(t, d, label=None):
    label = label or t
    if t in SUBLINK:
        return f'<a class="sub sublink" href="/{SUBLINK[t]}/"><h3>{e(label)}</h3><p>{e(d)}</p><span>Learn more →</span></a>'
    return f'<div class="sub"><h3>{e(label)}</h3><p>{e(d)}</p></div>'

def build_service(s):
    subs = "".join(sub_card(t,d) for t,d in s["subs"])
    links = " · ".join(f'<a href="/roofing-contractor-{c["slug"]}-in/">{c["name"]}</a>' for c in CITIES)
    extra = ""
    if s["slug"] == "home-additions":
        extra = f'''<h3 style="margin-top:2rem">Before &amp; after: a room addition in Indianapolis</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px">
<figure style="margin:0"><img src="{img("add_before2")}" alt="Old enclosed porch before a room addition by C.E. Enterprises" loading="lazy" style="width:100%;border-radius:10px"><figcaption>Before: worn porch enclosure</figcaption></figure>
<figure style="margin:0"><img src="{img("framing")}" alt="Room addition framing by C.E. Enterprises in Indianapolis" loading="lazy" style="width:100%;border-radius:10px"><figcaption>Framing on a new deck</figcaption></figure>
<figure style="margin:0"><img src="{img("add_sheath2")}" alt="Room addition sheathed with new roof tie-in" loading="lazy" style="width:100%;border-radius:10px"><figcaption>Sheathed, with the roof tied in</figcaption></figure>
<figure style="margin:0"><img src="{img("add_done")}" alt="Finished room addition with deck by C.E. Enterprises" loading="lazy" style="width:100%;border-radius:10px"><figcaption>After: finished addition and deck</figcaption></figure>
</div>'''
    pics = {"roofing":["roof_cedar","roof_slate","exterior_patio"],"siding":["siding_gray","siding_wrap","siding_crew","siding_porch","siding_ladders","add_done"],
            "home-additions":["add_before","framing","addition_wrap","add_done","add_int","add_int2"],"custom-home-builder":["new_build","framing","kitchen2"],
            "kitchen-remodeling":["kitchen1","kitchen2","showroom"],"bathroom-remodeling":["shower_glass","tub_free","bath_wood","bath_lit","bath_marble","bath_white"],
            "full-home-renovation":["showroom","reno_progress","kitchen2","deck","deck_stain","deck3"]}[s["slug"]]
    gal = "".join(f'<img src="{img(k,700)}" alt="{e(s["nav"])} project by C.E. Enterprises in Indianapolis, IN — {PHOTO_FILE[k].replace("-"," ")}" loading="lazy">' for k in pics)
    faqs = [(f"Do you offer {s['nav'].lower()} for commercial properties?","Yes. We work on both residential and commercial properties across the Indianapolis metro."),
            (f"Where do you offer {s['nav'].lower()}?","Indianapolis, Greenwood, Westfield, Noblesville, Avon and communities within about 40 miles of our Indianapolis shop."),
            ("How do I get a price?",f"Call {BIZ['phone']} or use the estimate form. Estimates are free.")]
    X = SERVICE_EXTRA.get(s["slug"], {})
    if X.get("faqs"): faqs = X["faqs"] + faqs
    faq, fsch = faq_html(faqs)
    svc_schema = {"@context":"https://schema.org","@type":"Service","serviceType":s["nav"],"provider":{"@type":"LocalBusiness","name":BIZ["name"],"telephone":BIZ["tel"]},"areaServed":[f'{c["name"]}, IN' for c in CITIES]}
    body = f'''
<section class="phero" style="--bg:url('{img(s["photo"],1800)}')"><div class="wrap"><p class="crumb"><a href="/">Home</a> / {s["nav"]}</p><h1>{s["h1"]}</h1><p class="lead">{e(s["intro"])}</p>
<div class="hero-cta"><a class="btn btn-gold btn-lg" href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a><a class="btn btn-ghost btn-lg" href="#quote">Free Estimate</a></div></div></section>
<section class="sec"><div class="wrap"><h2>{s["nav"]} Services</h2><div class="subs">{subs}</div>{extra}</div></section>
{X.get("more","")}
<section class="sec"><div class="wrap"><h2>Recent {s["nav"]} Work</h2><div class="gallery">{gal}</div></div></section>
{reviews_html()}
<section class="sec"><div class="wrap two"><div><h2>{s["nav"]} Near You</h2><p>We provide {s["nav"].lower()} for homes and businesses in {links} and the surrounding area — about a 40-mile radius from our shop at {BIZ["street"]}, Indianapolis.</p>
<ul class="checks"><li>Owner Chris Epple on every project</li><li>BBB Accredited since 2019</li><li>Residential &amp; commercial</li><li>Free estimates</li></ul></div><div id="quote">{quote_form()}</div></div></section>
{faq}'''
    page(f'/{s["slug"]}/', X.get("title", s["title"]), X.get("desc", s["desc"]), body, [svc_schema, fsch], imgabs(s["photo"]))

def build_kw(p):
    secs = "".join(f'<div class="kwsec"><h2>{e(h)}</h2>{b if b.lstrip().startswith("<") else "<p>"+b+"</p>"}</div>' for h,b in p["sections"])
    rc = ""
    if p["res"] or p["com"]:
        rc = f'''<section class="sec alt"><div class="wrap"><h2>Residential &amp; Commercial {e(p["nav"])}</h2><div class="subs two-up">
<div class="sub"><h3>Residential</h3><p>{e(p["res"])}</p></div><div class="sub"><h3>Commercial</h3><p>{e(p["com"])}</p></div></div></div></section>'''
    links = " · ".join(f'<a href="/roofing-contractor-{c["slug"]}-in/">{c["name"]}</a>' for c in CITIES)
    related = "".join(f'<li><a href="/{q["slug"]}/">{q["nav"]}</a></li>' for q in PAGES if q["slug"]!=p["slug"])
    faq, fsch = faq_html(p["faqs"])
    ans = f'<section class="sec"><div class="wrap narrow post"><div class="answer"><b>Short answer</b><p>{p["answer"]}</p></div></div></section>' if p.get("answer") else ""
    svc_schema = {"@context":"https://schema.org","@type":"Service","serviceType":p["nav"],"name":p["h1"],
                  "provider":{"@type":"RoofingContractor","name":BIZ["name"],"telephone":BIZ["tel"],"address":{"@type":"PostalAddress","streetAddress":BIZ["street"],"addressLocality":BIZ["city"],"addressRegion":BIZ["state"],"postalCode":BIZ["zip"]}},
                  "areaServed":[f'{c["name"]}, IN' for c in CITIES]}
    crumb = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":p["nav"],"item":f'{DOMAIN}/{p["slug"]}/'}]}
    body = f'''
<section class="phero" style="--bg:url('{img(p["photo"],1800)}')"><div class="wrap"><p class="crumb"><a href="/">Home</a> / {p["nav"]}</p><h1>{e(p["h1"])}</h1><p class="lead">{e(p["intro"])}</p>
<div class="hero-cta"><a class="btn btn-gold btn-lg" href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a><a class="btn btn-ghost btn-lg" href="#quote">Free Estimate</a></div>
<ul class="trust"><li>★ 4.8 Google rating</li><li>BBB Accredited since 2019</li><li>Residential &amp; Commercial</li></ul></div></section>
{ans}<section class="sec"><div class="wrap kwgrid">{secs}</div></section>
{rc}
{reviews_html()}
<section class="sec"><div class="wrap two"><div><h2>{e(p["nav"])} Near You</h2><p>C.E. Enterprises provides {e(p["nav"].lower())} in {links} and the surrounding area — about a 40-mile radius from our shop at {BIZ["street"]}, Indianapolis.</p>
<h3>Related services</h3><ul class="links">{related}</ul></div><div id="quote">{quote_form(f"Free {p['nav']} Estimate")}</div></div></section>
{faq}'''
    page(f'/{p["slug"]}/', p["title"], p["desc"], body, [svc_schema, crumb, fsch], imgabs(p["photo"]))

def build_city(c):
    n = c["name"]
    roof = SERVICES[0]
    types = "".join(sub_card(t, d, f"{t} in {n}") for t,d in roof["subs"] if t in ("Shingle Roofs","Metal Roofs","Rubber (EPDM) & Flat Roofs","Tile & Specialty Roofs"))
    other = "".join(f'<li><a href="/{s["slug"]}/">{s["nav"]} in {n}</a></li>' for s in SERVICES[1:])
    near = ", ".join(c["near"])
    blocks = [
     ("roof-repair", f"Roof Repair in {n}", f"Leaks, missing or lifted shingles, failed flashing around chimneys and skylights, cracked pipe boots and wind damage. We find the actual source of the leak, fix it properly and tell you honestly whether the rest of your roof is in good shape. Most {n} roof repair calls start with a ceiling stain or shingles in the yard after a storm."),
     ("roof-replacement", f"Roof Replacement in {n}", f"When repairs stop making sense, we replace the roof start to finish: tear-off down to the deck, replacement of any soft decking, new underlayment, flashing and ventilation, then the new roof and a magnetic nail sweep. Chris walks you through materials and timing before work starts."),
     ("roof-inspection", f"Roof Inspections in {n}", f"Buying or selling a home, checking after a storm, or getting ready for winter? We inspect from the roof and the attic, photograph every problem area and give you a straight answer: repair, replace, or leave it alone."),
     ("storm-damage-roof-repair", f"Storm Damage & Emergency Roof Repair in {n}", f"Wind, hail and fallen limbs can open a roof in minutes. We secure the roof first to stop water getting in, then document the damage with photos and a written scope you can give your insurance adjuster."),
     ("siding", f"Siding in {n}", f"Siding installation, replacement and repair, often done together with the roof so the whole exterior is weather-tight at once, with one crew and one schedule."),
    ]
    svc = "".join(f'<div class="kwsec"><h2>{e(h)}</h2><p>{e(t)}</p><p><a href="/{slug}/">More about {e(h.split(" in ")[0].lower())} →</a></p></div>' for slug,h,t in blocks)
    faqs = [(f"Do you do roof repair and roof replacement in {n}, IN?",f"Yes. We handle roof repair, roof replacement, inspections and storm damage in {n} and the rest of {c['county']}, for homes and commercial buildings. Call {BIZ['phone']}."),
            (f"How much does a roof replacement cost in {n}?","It depends on the size and pitch of the roof, the material, how many layers come off and whether any decking needs replacing. We give a free on-site estimate with a written scope and price, so you see exactly what you're paying for."),
            (f"Can you come out quickly for a roof leak in {n}?",f"Call {BIZ['phone']}. For active leaks and storm damage we secure the roof first so no more water gets in, then plan the repair."),
            ("Do you help with insurance claims after storm damage?","We document the damage with photos and a written scope you can give your adjuster. What your policy covers depends on your insurer and your coverage."),
            (f"What areas around {n} do you serve?",f"{n} ({c['zips']}) and nearby communities including {near}. We work within about 40 miles of our Indianapolis shop."),
            (f"Do you install siding and build home additions in {n}?","Yes. Siding installation and replacement, room additions, kitchens, bathrooms and full renovations, all from one owner-operated contractor.")]
    faq, fsch = faq_html(faqs)
    crumb = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":f"Roofing in {n}, IN","item":f'{DOMAIN}/roofing-contractor-{c["slug"]}-in/'}]}
    svc_schema = {"@context":"https://schema.org","@type":"Service","serviceType":"Roofing","name":f"Roof repair and roof replacement in {n}, IN",
                  "provider":{"@type":"RoofingContractor","name":BIZ["name"],"telephone":BIZ["tel"]},"areaServed":{"@type":"City","name":f"{n}, IN","containedInPlace":{"@type":"AdministrativeArea","name":f"{c['county']}, Indiana"}}}
    body = f'''
<section class="phero" style="--bg:url('{img("roof_slate",1800)}')"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Service Areas / {n}</p>
<h1>Roofing Company in {n}, IN: Roof Repair &amp; Replacement</h1><p class="lead">Roof repair, roof replacement, roof inspections, storm damage and siding for {n} homes and businesses. {e(c["note"])}</p>
<div class="hero-cta"><a class="btn btn-gold btn-lg" href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a><a class="btn btn-ghost btn-lg" href="#quote">Free Estimate</a></div>
<ul class="trust"><li>★ 4.8 Google rating</li><li>BBB Accredited since 2019</li><li>Owner on every job</li></ul></div></section>
<section class="sec"><div class="wrap kwgrid">{svc}</div></section>
<section class="sec alt"><div class="wrap"><h2>Roof Types We Work On in {n}</h2><div class="subs">{types}</div>
<p>Need more than a roof? We also handle:</p><ul class="links">{other}<li><a href="/commercial-roofing/">Commercial roofing in {n}</a></li><li><a href="/general-contractor/">General contractor in {n}</a></li></ul></div></section>
{reviews_html()}
<section class="sec"><div class="wrap two"><div><h2>Serving {n} and {c["county"]}</h2>
<p><b>ZIP codes:</b> {c["zips"]}<br><b>Nearby communities:</b> {e(near)}</p>
<h3>Why {n} homeowners call C.E. Enterprises</h3>
<ul class="checks"><li>Owner-operated: you work directly with Chris Epple</li><li>BBB Accredited since 2019</li><li>4.8★ Google rating</li><li>Roofing, siding and remodeling under one contractor</li><li>Residential &amp; commercial</li></ul></div>
<div id="quote">{quote_form(f"Free Estimate in {n}")}</div></div></section>
{faq}'''
    page(f'/roofing-contractor-{c["slug"]}-in/', f'Roof Repair & Replacement {n}, IN | Roofing Company | C.E. Enterprises',
         f'Roofing company in {n}, IN: roof repair, roof replacement, inspections and storm damage. Owner-operated, BBB accredited, 4.8★ on Google. Free estimates: (317) 402-9681.', body, [svc_schema, crumb, fsch])

def build_blog():
    def load_html_post(f):
        # posts/*.html: first line is <!--{json header}-->, rest is the article body HTML
        raw = open(f, encoding="utf-8").read()
        head, body = raw.split("-->", 1)
        meta = json.loads(head.strip()[4:])
        meta["body"] = body.strip()
        return meta
    posts = POSTS + [json.load(open(f)) for f in sorted(glob.glob("posts/*.json"))] + [load_html_post(f) for f in sorted(glob.glob("posts/*.html"))]
    posts.sort(key=lambda p: p["date"], reverse=True)
    for p in posts:
        art = {"@context":"https://schema.org","@type":"BlogPosting","headline":p["title"],"description":p["desc"],"datePublished":p["date"],"image":imgabs(p["photo"]),
               "author":{"@type":"Person","name":BIZ["owner"]},"publisher":{"@type":"Organization","name":BIZ["name"],"logo":{"@type":"ImageObject","url":DOMAIN+"/img/logo.png"}},
               "mainEntityOfPage":f'{DOMAIN}/blog/{p["slug"]}/', "dateModified": p.get("updated", p["date"]),
               "about": p.get("about", []), "keywords": ", ".join(p.get("keywords", []))}
        schemas = [art]
        extra = ""
        if p.get("faqs"):
            fsec, fsch = faq_html(p["faqs"]); extra += fsec; schemas.append(fsch)
        if p.get("sources"):
            extra += '<section class="sec"><div class="wrap narrow post sources"><h2>Sources</h2><ul>' + "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t,u in p["sources"]) + '</ul></div></section>'
        crumb = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"Blog","item":DOMAIN+"/blog/"},{"@type":"ListItem","position":3,"name":p["title"],"item":f'{DOMAIN}/blog/{p["slug"]}/'}]}
        schemas.append(crumb)
        upd = f' · Updated {datetime.date.fromisoformat(p["updated"]).strftime("%B %d, %Y")}' if p.get("updated") and p["updated"] != p["date"] else ""
        body = f'''<section class="phero short" style="--bg:url('{img(p["photo"],1800)}')"><div class="wrap narrow"><p class="crumb"><a href="/">Home</a> / <a href="/blog/">Blog</a></p><h1>{e(p["title"])}</h1>
<p class="meta">By {BIZ["owner"]}, owner of C.E. Enterprises · {datetime.date.fromisoformat(p["date"]).strftime("%B %d, %Y")}{upd}</p></div></section>
<article class="sec"><div class="wrap narrow post">{p["body"]}</div></article>
{extra}
<section class="sec alt"><div class="wrap narrow">{quote_form("Free Estimate")}</div></section>'''
        page(f'/blog/{p["slug"]}/', p.get("seo_title", p["title"] + " | C.E. Enterprises"), p["desc"], body, schemas, imgabs(p["photo"]))
    cards = "".join(f'<a class="card" href="/blog/{p["slug"]}/"><img src="{img(p["photo"],800)}" alt="" loading="lazy"><div><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p><span>Read more →</span></div></a>' for p in posts)
    page("/blog/", "Roofing, Siding & Remodeling Blog | C.E. Enterprises Indianapolis",
         "Roofing, siding, home addition and remodeling advice for Indianapolis-area homeowners from C.E. Enterprises.",
         f'<section class="phero short" style="--bg:url(\'{img("roof_cedar",1800)}\')"><div class="wrap"><h1>Roofing &amp; Remodeling Blog</h1><p class="lead">Straight answers for Indianapolis-area homeowners.</p></div></section><section class="sec"><div class="wrap"><div class="cards">{cards}</div></div></section>')
    # RSS feed (for Blotato / social pipeline)
    items = "".join(f'''<item><title>{e(p["title"])}</title><link>{DOMAIN}/blog/{p["slug"]}/</link><guid>{DOMAIN}/blog/{p["slug"]}/</guid>
<pubDate>{datetime.datetime.fromisoformat(p["date"]+"T09:00:00-04:00").strftime("%a, %d %b %Y %H:%M:%S %z")}</pubDate><description>{e(p["desc"])}</description>
<enclosure url="{e(imgabs(p["photo"]))}" type="image/jpeg" length="0"/></item>''' for p in posts)
    open("public/feed.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>C.E. Enterprises Blog</title><link>{DOMAIN}/blog/</link><description>Roofing, siding and remodeling advice for the Indianapolis area.</description><language>en-us</language>{items}</channel></rss>')
    return posts

def build_thanks():
    revs = "".join(f'<figure class="rev"><div class="stars">★★★★★</div><blockquote>“{e(t)}”</blockquote><figcaption>— {e(n)}, Google review</figcaption></figure>' for n,t in REVIEWS[:3])
    gal = "".join(f'<img src="{img(k,600)}" alt="C.E. Enterprises project" loading="lazy">' for k in ["exterior_patio","kitchen2","roof_slate","shower_glass","framing","bath_wood"])
    body = f'''
<section class="ty-hero" style="--bg:url('{img("exterior_patio",1800)}')"><div class="wrap ty-in">
 <div class="ty-check" aria-hidden="true"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg></div>
 <p class="eyebrow light">Request received</p>
 <h1>Thank you. Your estimate request is in.</h1>
 <p class="lead">Chris Epple, the owner of C.E. Enterprises, reviews every request personally. You'll hear from us by phone during business hours, Monday to Friday, 7 AM to 7 PM.</p>
 <div class="hero-cta"><a class="btn btn-gold btn-lg" href="tel:{BIZ["tel"]}">Need us now? Call {BIZ["phone"]}</a><a class="btn btn-ghost btn-lg" href="/#work">See Our Work</a></div>
</div></section>
<section class="sec"><div class="wrap"><p class="eyebrow">What happens next</p><h2>From Your Request to a Written Estimate</h2>
<ol class="ty-steps">
 <li><b>We call you</b><span>Chris calls to hear what's going on and set a time to come out.</span></li>
 <li><b>On-site visit</b><span>We inspect, take photos and talk through the options with you.</span></li>
 <li><b>Written estimate</b><span>A clear scope and price, with no pressure and no surprises.</span></li>
 <li><b>We get to work</b><span>One crew, a clean job site and updates through the final walkthrough.</span></li>
</ol></div></section>
<section class="sec alt"><div class="wrap two"><div>
 <p class="eyebrow">Save time on the visit</p><h2>Have These Ready</h2>
 <ul class="checks"><li>Photos of the problem area: leaks, stains, damaged shingles or siding</li><li>The rough age of your roof or siding, if you know it</li><li>Your insurance claim number, if the damage came from a storm</li><li>A few days and times that work for an on-site visit</li></ul>
 <p>Active leak or storm damage? Don't wait for our call. Phone <a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a> now.</p></div>
 <div class="ty-card"><img src="{LOGO}" alt="" width="72" height="70"><h3>{e(BIZ["name"])}</h3>
 <p>{BIZ["street"]}<br>{BIZ["city"]}, {BIZ["state"]} {BIZ["zip"]}</p>
 <p><a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a><br><a href="mailto:{BIZ["email"]}">{BIZ["email"]}</a></p>
 <ul class="ty-badges"><li>★ 4.8 on Google</li><li>BBB Accredited since 2019</li><li>Owner-operated</li></ul>
 <a class="btn btn-green" href="{BIZ["facebook"]}" target="_blank" rel="noopener">Follow us on Facebook</a></div></div></section>
<section class="sec"><div class="wrap"><p class="eyebrow">Recent projects</p><h2>While You Wait, See Our Work</h2><div class="gallery">{gal}</div></div></section>
<section class="sec alt"><div class="wrap"><p class="eyebrow">4.8 ★ on Google</p><h2>What Your Neighbors Say</h2><div class="revs">{revs}</div>
<p class="center"><a class="btn btn-outline" href="/blog/">Read our roofing guides</a></p></div></section>'''
    page("/thank-you/", "Thank You | C.E. Enterprises Indianapolis", "Your estimate request has been received. Here's what happens next.", body, None, None, noindex=True)

def main():
    if os.path.exists("public"): shutil.rmtree("public")
    os.makedirs("public/img"); open("public/img/logo.png","wb").write(__import__("base64").b64decode(LOGO_B64)); shutil.copy("style.css","public/style.css")
    if os.path.isdir("photos"): shutil.copytree("photos","public/photos")
    build_home()
    for s in SERVICES: build_service(s)
    for c in CITIES: build_city(c)
    for p in PAGES: build_kw(p)
    posts = build_blog()
    urls = ["/"]+[f'/{s["slug"]}/' for s in SERVICES]+[f'/{p["slug"]}/' for p in PAGES]+[f'/roofing-contractor-{c["slug"]}-in/' for c in CITIES]+["/blog/"]+[f'/blog/{p["slug"]}/' for p in posts]
    today = datetime.date.today().isoformat()
    open("public/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)+"</urlset>")
    import base64 as _b
    for _name, _data in [("favicon.ico", FAVICON_ICO), ("icon-192.png", ICON_192), ("icon-512.png", ICON_512), ("apple-touch-icon.png", APPLE_180)]:
        open(f"public/{_name}", "wb").write(_b.b64decode(_data))
    # Google Search Console verification (keep this file live to stay verified)
    open("public/googlee8ada53be5805e5a.html","w").write("google-site-verification: googlee8ada53be5805e5a.html")
    open("public/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    rw=[{"source":f"/p/{k}-:w(\\d+).jpg","destination":f"{G}{v}=w:w"} for k,v in P.items()]
    json.dump({"trailingSlash":True,"rewrites":rw,"headers":[{"source":"/p/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=604800"}]}]},open("public/vercel.json","w"),indent=0)
    print(len(urls), "pages built")

if __name__ == "__main__": main()
