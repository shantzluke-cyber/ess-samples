from site_tpl import build
build(dict(
    slug="kerrco", imgdir="kerrco", name="KerrCo", type="HomeAndConstructionBusiness", town="Owen Sound",
    tag="Small jobs 'n all, especially in older homes",
    sub="Solid work and fair prices from Zak Kerr. Repairs, tile, decks, porches and the projects that have been nagging you, in Owen Sound and area.",
    phone="(519) 378-5086", email="kerrco1977@gmail.com", addr="Owen Sound & Area, ON",
    colors=("#1d2e6b", "#f2f4fa", "#2d4bb3"), font="'Fraunces', serif",
    logo="logo.png", hero="hero.jpg", hero_pos="center", hero_pos_m="35% center", about_img="zak.jpg",
    badge="All jobs done well · Owen Sound & Area",
    about_h="Hi, I'm Zak",
    about=["KerrCo is my one-man handyman business in Owen Sound. I take on the jobs bigger contractors pass on: repairs, tile, trim, porches and decks, especially in older homes that need a careful touch.",
           "You deal with me from the first call to the final clean-up. Solid work, fair prices, and all jobs done well."],
    services=[("Repairs & small jobs", "The list of things that have been bugging you."),
              ("Tile & flooring", "Hearths, floors and backsplashes."),
              ("Decks & porches", "Repairs, rebuilds and porch roofs."),
              ("Older homes", "Careful work that respects the house.")],
    ba=("hearth-before.jpg", "hearth-after.jpg", "Cracked fireplace hearth, re-tiled with new trim."), ba_h="Before & after",
    gallery=[("fireplace.jpg", "Finished fireplace hearth"), ("deck.jpg", "Deck and patio work"), ("hearth-before-close.jpg", "What we started with: cracked tile")],
    gallery_h="Recent jobs", cta="Call or text Zak",
    note="Your service area and the best times to reach you would go here.",
))
print("ok")
