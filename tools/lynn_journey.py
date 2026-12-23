from journey_tpl import build
build(dict(
    slug="lynns-nails", jdir="lynn", first="there", biz="Lynn's Nails",
    lead="It's a free sample made with your logo and your own nail photos, ready to look at now. Nothing is live and nothing is charged unless you say go.",
    searched="Searched on Google Maps from Guelph, ON, December 23, 2026.",
    frames=[
        ("1-search.jpg", "Google Maps results for nail salon Guelph", "",
         'A new customer searches <i>"nail salon Guelph."</i> <b>Google Maps shows them about 60 salons,</b> so they have lots of choices.'),
        ("2-listing.jpg", "Lynn's Nails Google listing, 4.4 stars", "good",
         'They find you, and <b>you look great: 4.4 stars from 109 reviews.</b>'),
        ("3-facebook.jpg", "Lynn's Nails Facebook page", "bad",
         'But your Google listing has <b>no website and still says "Claim this business,"</b> so there\'s nowhere to see prices or book. Customers have to find your Facebook page on their own.'),
        ("4-bookonline.jpg", "Guelph nail salons on Google Maps with Book online buttons", "",
         '<b>Many salons near you show "Book online" right on Google,</b> so a new client can book in one tap.'),
        ("5-yoursite.jpg", "Lynn's Nails sample website on a phone", "good",
         '<b>With your site:</b> your work, your services and a one-tap call button, linked from your Google listing. We\'d help you claim it too.'),
    ],
    extras=["Help claiming your Google listing, so you control your hours, photos and website link"],
    faq=[("My Google listing says \"Claim this business.\" What does that mean?", "It means nobody has taken ownership of it yet, so you can't edit your hours, photos or website link. Claiming it is free, and we'll walk you through it."),
         ("Can customers book online?", "Right now the site has a one-tap call button. If you'd like online booking, we can connect a free booking tool like Square Appointments.")],
    domains=["lynnsnails.ca", "lynnsnailsguelph.ca", "lynnsnails.com"], domains_date="December 23, 2026",
))
print("ok")
