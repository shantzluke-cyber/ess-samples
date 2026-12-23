from journey_tpl import build
build(dict(
    slug="olgas-cafe", jdir="olga", first="Olga", biz="Olga's Cafe",
    lead="It's a free sample made with your logo, your own food photos and the prices from your menu board, ready to look at now. Nothing is live and nothing is charged unless you say go.",
    searched="Searched on Google Maps from Owen Sound, ON, December 23, 2026.",
    frames=[
        ("1-search.jpg", "Google Maps results for cafe Owen Sound", "",
         'Someone searches <i>"cafe Owen Sound."</i> <b>Google Maps shows them about 30 cafes and restaurants</b> to choose from.'),
        ("2-listing.jpg", "Olga's Cafe Google listing, 5.0 stars", "good",
         'They find you, and <b>you look amazing: a perfect 5.0 stars from 42 reviews.</b>'),
        ("3-facebook.jpg", "Olga's Cafe Facebook profile", "bad",
         'They tap "Website" and land on a <b>personal Facebook profile</b> ("Add friend"), so there are no reviews, no menu and no hours to check.'),
        ("4-nearby.jpg", "Other Owen Sound cafes on Google Maps", "",
         '<b>Other spots nearby show their menu and details right away,</b> and people often pick whichever answers their questions first.'),
        ("5-yoursite.jpg", "Olga's Cafe sample website on a phone", "good",
         '<b>With your site:</b> your menu and prices, your hours, your photos and directions to Heritage Place, all in one place.'),
    ],
    extras=["Your menu and prices kept up to date: just text us a photo of the board when it changes"],
    faq=[("I don't use a computer much. Is that a problem?", "Not at all. You never have to log in to anything. If something changes, send us a text or a photo and we'll update it for you.")],
    domains=["olgascafe.ca", "olgascafeowensound.ca", "olgascafe.com"], domains_date="December 23, 2026",
))
print("ok")
