from journey_tpl import build
build(dict(
    slug="iron-wrench-auto", jdir="ironwrench", first="Adam", biz="Iron Wrench Auto",
    lead="It's a free sample built from your Facebook page and services, ready to look at now. Nothing is live and nothing is charged unless you say go.",
    searched="Searched on Google Maps for the Owen Sound area, December 23, 2026.",
    frames=[
        ("1-search.jpg", "Google Maps results for mobile mechanic Owen Sound", "",
         'Someone searches <i>"mobile mechanic Owen Sound."</i> <b>Google shows 29 results, and you come up around #25.</b> Most of the ones above you have a Website button.'),
        ("2-listing.jpg", "Iron Wrench Auto Google listing", "bad",
         'When they find you, <b>your listing has no reviews, no website and a random street photo.</b> Nothing tells them you come to them.'),
        ("3-facebook.jpg", "Iron Wrench Auto Facebook page", "good",
         'Your Facebook explains it well: <b>mobile, licensed 310S, evenings and weekends.</b> But new customers searching Google never see it.'),
        ("5-yoursite.jpg", "Iron Wrench Auto sample website on a phone", "good",
         '<b>With your site:</b> "I come to you" up front, your services and your service area, so customers stop asking if you come to their town.'),
    ],
    extras=["Help updating your Google listing: photos, a website link and asking happy customers for reviews"],
    faq=[("Customers keep asking if I come to their town. Can the site answer that?", "Yes. We'd list your service area right on the site, so people know before they call."),
         ("Are those your photos?", "They're placeholders for the sample. Send us a few of your own work, your van or you on a job, and we'll swap them in.")],
    domains=["ironwrenchauto.ca", "ironwrenchmobile.ca", "ironwrenchauto.com"], domains_date="December 23, 2026",
))
print("ok")
