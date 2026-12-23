from journey_tpl import build
build(dict(
    slug="hair-by-natalie", jdir="natalie", first="Natalie", biz="Hair by Natalie",
    lead="It's a free sample made with your logo, your photos and your real prices, ready to look at now. Your Square booking already works on it. Nothing is live and nothing is charged unless you say go.",
    searched="Searched on Google Maps from Barrie, ON, December 23, 2026.",
    frames=[
        ("1-search.jpg", "Google Maps results for hair salon Barrie", "",
         'A new customer searches <i>"hair salon Barrie."</i> <b>Google Maps shows them more than 50 salons,</b> so they have lots of choices.'),
        ("2-listing.jpg", "Hair by Natalie Google listing, 4.8 stars", "good",
         'They find you, and <b>you look great: 4.8 stars on Google,</b> plus 100% recommend on Facebook.'),
        ("3-facebook.jpg", "Hair by Natalie Facebook page", "bad",
         'Your Google listing has no "Book online" button, so they tap "Website" and <b>land on Facebook.</b> Your booking is there, but it\'s an extra step, and your prices aren\'t.'),
        ("4-bookonline.jpg", "Barrie salons on Google Maps with Book online buttons", "",
         '<b>Many salons near you show "Book online" right on Google,</b> so a new client books in one tap.'),
        ("5-yoursite.jpg", "Hair by Natalie sample website on a phone", "good",
         '<b>With your site:</b> your prices, your work and a "Book online" button that goes <b>straight to your Square booking.</b> We\'d help add that booking link to your Google listing too.'),
    ],
    extras=["Works with your existing Square online booking: nothing to change or move"],
    faq=[("Does my Square booking still work?", "Yes. Your booking stays exactly as it is. The \"Book online\" buttons on your site go straight to your Square booking page, and we'd help you add that link to your Google listing.")],
    domains=["hairbynataliebarrie.ca", "hairbynataliebarrie.com", "nataliehairbarrie.ca"], domains_date="December 23, 2026",
))
print("ok")
