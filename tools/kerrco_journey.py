from journey_tpl import build
build(dict(
    slug="kerrco", jdir="kerrco", first="Zak", biz="KerrCo",
    lead="It's a free sample made with your logo, your own job photos and a before-and-after of your hearth work, ready to look at now. Nothing is live and nothing is charged unless you say go.",
    searched="Searched on Google Maps for the Owen Sound area, December 23, 2026.",
    frames=[
        ("1-search.jpg", "Google Maps results for handyman Owen Sound", "",
         'A homeowner searches <i>"handyman Owen Sound."</i> <b>Google shows them 19 businesses, and 13 of them have a website.</b>'),
        ("2-notfound.jpg", "Google Maps search for KerrCo Owen Sound", "bad",
         '<b>KerrCo isn\'t one of them.</b> Even searching your name, Google shows a different "Kerr" business. You don\'t have a Google listing yet.'),
        ("3-facebook.jpg", "KerrCo Facebook page", "good",
         'Your Facebook page shows great work and 200 followers, but <b>only people who already know your name can find it.</b>'),
        ("5-yoursite.jpg", "KerrCo sample website on a phone", "good",
         '<b>With your site and a Google listing:</b> new customers searching for a handyman can find you, see your work and call you in one tap.'),
    ],
    extras=["Free help setting up your Google Business listing, so homeowners can find you on Google Maps"],
    faq=[("I don't have a Google listing. Can you help?", "Yes. Setting one up is free, and we'll walk you through it. Your new website would be linked right on it."),
         ("Can you add more before-and-afters later?", "Anytime. Text us photos of a finished job and we'll add them to your site.")],
    domains=["kerrco.ca", "kerrcoowensound.ca", "kerrcohandyman.ca"], domains_date="December 23, 2026",
))
print("ok")
