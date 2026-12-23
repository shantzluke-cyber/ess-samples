from journey_tpl import build
build(dict(
    slug="tonic-hair-studio", jdir="tonic", first="there", biz="Tonic Hair Studio",
    lead="It's a free sample made with your logo, your storefront and your own client photos, ready to look at now. Nothing is live and nothing is charged unless you say go.",
    searched="Searched on Google Maps from Peterborough, ON, December 23, 2026.",
    frames=[
        ("1-search.jpg", "Google Maps results for hair salon Peterborough", "",
         'A new client searches <i>"hair salon Peterborough."</i> <b>Google Maps shows them more than 50 salons,</b> so they have lots of choices.'),
        ("2-listing.jpg", "Tonic Hair Studio Google listing, 4.7 stars", "good",
         'They find you, and <b>you look great: 4.7 stars from 82 reviews</b> and 20+ years downtown.'),
        ("3-facebook.jpg", "Tonic Hair Studio Facebook page", "bad",
         'Your Google website link goes to <b>Facebook,</b> and your own address, <b>tonichairstudio.ca, just forwards there too.</b> No prices, no services page, and booking means "call us or DM."'),
        ("4-bookonline.jpg", "Peterborough salons on Google Maps with Book online buttons", "",
         '<b>Many salons near you show "Book online" right on Google,</b> so a new client can book in one tap.'),
        ("5-yoursite.jpg", "Tonic Hair Studio sample website on a phone", "good",
         '<b>With your site:</b> your work, your services and a one-tap call button, <b>on the address you already own.</b>'),
    ],
    extras=["Uses the web address you already own, tonichairstudio.ca: no new domain needed"],
    faq=[("We already own tonichairstudio.ca. Can we use it?", "Yes, and that's the plan. Right now it just forwards to Facebook. We'd point it at your new site instead, and it stays yours."),
         ("Can clients book online?", "Right now the site has a one-tap call button. If you'd like online booking, we can connect a booking tool like Square Appointments.")],
    domains=["tonichairstudio.ca (you already own this one)"], domains_date="December 23, 2026",
))
print("ok")
