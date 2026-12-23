from journey_tpl import build
build(dict(
    slug="miyanails", jdir="miya", first="there", biz="MiyaNails",
    lead="It's a free sample made with your own nail photos, ready to look at now. Nothing is live and nothing is charged unless you say go.",
    searched="Searched on Google Maps from Barrie, ON, December 23, 2026.",
    frames=[
        ("1-search.jpg", "Google Maps results for nail salon Barrie", "",
         'A new client searches <i>"nail salon Barrie."</i> <b>Google Maps shows them almost 60 salons,</b> and you show up around #39.'),
        ("2-listing.jpg", "MiyaNails Google listing, 5.0 stars", "good",
         'When they do find you, <b>you look amazing: a perfect 5.0 stars from 73 reviews.</b>'),
        ("3-facebook.jpg", "MiyaNails Facebook page", "bad",
         'They tap "Website" and land on Facebook, where <b>there\'s no booking button</b> and your link goes to YouTube. Booking means a WhatsApp message.'),
        ("4-bookonline.jpg", "Barrie nail salons on Google Maps", "",
         '<b>About half the salons near you show "Book online" right on Google,</b> so a new client can book in one tap.'),
        ("5-yoursite.jpg", "MiyaNails sample website on a phone", "good",
         '<b>With your site:</b> your work front and centre, your services and a clear "Book an appointment" button, linked from Google.'),
    ],
    extras=["A real booking button: we can connect a free booking tool like Square Appointments"],
    faq=[("Will a website help me show up higher on Google?", "It can help over time, since Google likes listings that link to a real website, but no one can promise a spot. What it does right away is give people who find you a clear way to see your work and book."),
         ("Can clients book online?", "Yes. We can connect a free booking tool like Square Appointments so clients pick a time themselves.")],
    domains=["miyanails.ca", "miyanailsbarrie.ca"], domains_date="December 23, 2026",
))
print("ok")
