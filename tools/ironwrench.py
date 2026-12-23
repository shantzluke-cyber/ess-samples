from site_tpl import build
build(dict(
    slug="iron-wrench-auto", imgdir="ironwrench", name="Iron Wrench Auto", type="AutoRepair", town="Owen Sound",
    tag="Mobile auto repair. I come to you.",
    sub="Tire swaps, brakes, diagnostics and maintenance at your home or work, from a licensed 310S technician. Evenings and weekends available.",
    phone="(226) 256-9383", email="ironwrenchauto.mobile@gmail.com", addr="Owen Sound & surrounding area, ON",
    colors=("#1c1f24", "#f3f4f6", "#d0521b"), font="'Fraunces', serif",
    logo="", hero="hero.jpg", hero_pos="center", hero_pos_m="60% center", about_img="brakes.jpg",
    badge="Licensed 310S Automotive Service Technician",
    about_h="Hi, I'm Adam",
    about=["I'm a licensed 310S Automotive Service Technician based in Owen Sound. I started Iron Wrench Auto to offer honest, reliable mobile service without the hassle of a shop visit.",
           "I come right to your driveway or workplace, so you don't lose half a day waiting at a garage. Fair pricing, clear communication, and the job done right the first time."],
    services=[("Tire swaps", "Seasonal changeovers on rims, with a re-torque check."),
              ("Brakes & suspension", "Pads, rotors and the squeal you've been ignoring."),
              ("Diagnostics", "Check-engine lights and warning signs."),
              ("Maintenance", "Batteries, fluids, and on-site pre-safety inspections.")],
    prices=[("Tire swap (on rims)", "$90"), ("Brakes", "Ask for a quote"), ("Diagnostics", "Ask for a quote"), ("Battery replacement", "Ask for a quote")],
    prices_h="Services & prices", prices_note="For the owner: we'd add your real prices so customers know what to expect before they call.",
    gallery=[("winter.jpg", "Winter tire changeovers in your driveway"), ("brakes.jpg", "Brake jobs done on site"), ("hero.jpg", "Mobile service across Owen Sound")],
    gallery_h="Where I work", cta="Call or text Adam",
    photo_note="Photos are placeholders until we can use your own, and anything can be changed.",
    note="Service area (Owen Sound, Port Elgin, Wiarton, Meaford and in between?), hours and evening/weekend availability would go here, so customers stop asking 'Do you come to my town?'",
))
print("ok")
