from site_tpl import build
build(dict(
    slug="miyanails", imgdir="miya", name="MiyaNails", type="NailSalon", town="Barrie",
    tag="Detailed, hand-painted nail art in Barrie",
    sub="Gel nails, French tips and custom designs from a cozy, women-owned studio. By appointment.",
    phone="(647) 865-5266", email="", addr="65 Tunbridge Rd, Barrie, ON L4M 6S9",
    colors=("#3a2630", "#fbf3f5", "#b8233a"), font="'Playfair Display', serif",
    logo="", hero="hero.jpg", hero_pos="center right", hero_pos_m="78% center", about_img="snowflake.jpg",
    badge="5.0 stars from 73 Google reviews · Women-owned",
    about_h="Every set painted by hand",
    about=["MiyaNails is a small, women-owned nail studio in Barrie's north end. Every design is painted by hand, from soft French tips to bows, snowflakes and jewels.",
           "Appointments only, so you get one-on-one time and never a rushed set. Message or call to book."],
    services=[("Gel manicures", "Long-lasting gel colour on natural nails."),
              ("Extensions", "Almond, oval and square shapes in every length."),
              ("Hand-painted art", "Bows, snowflakes, stripes and custom designs."),
              ("French & ombré", "Classic French, glitter tips and soft ombré.")],
    prices=[("Gel manicure", "Ask us"), ("Gel extensions", "Ask us"), ("Nail art", "Ask us"), ("French tips", "Ask us"), ("Removal", "Ask us")],
    prices_h="Services", prices_note="For the owner: your price list would go here, plus a real online booking button.",
    gallery=[("bows.jpg", "Red bows and snowflakes"), ("jewels.jpg", "Jewelled French tips"), ("giftred.jpg", "Gift-wrapped reds"),
             ("french.jpg", "Classic French with gold snowflake"), ("snowflake.jpg", "Silver candy-cane snowflakes")],
    gallery_h="Recent sets", cta="Book an appointment", call_label="Call",
    note="Your hours and an online booking link would live here, instead of WhatsApp.",
))
print("ok")
