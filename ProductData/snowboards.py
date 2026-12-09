import json

SNOWBOARDS = [
# This is going to be organized by price point so the cheapest to the most expensive.

    # Bataleon
        # Mens Snowboards
    {
        # Identity
        "name": "Whatever",
        "brand": "Bataleon",
        "gender": ["mens", "womens"],
        "price": "579.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100309170_1.png?v=1780608050",

        # Riding Style
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate", "advanced"],

        # Riding Characteristics
        "terrain": ["everything"],
        "conditions": ["everything"],
        "feel": ["balanced"],
        "traits": ["soft", "butter", "rails", "jumps"],

        "shape": "Directional-Twin",
        "profile": "Camber",
        "flex": 5,

        # Sizing
        "sizes": [
            {
                "length": 138,
                "width": "Regular",
                "waistWidth": 23.6,
                "minWeight": 91,
                "maxWeight": 135
            },
            {
                "length": 144,
                "width": "Regular",
                "waistWidth": 24.2,
                "minWeight": 104,
                "maxWeight": 148
            },
            {
                "length": 148,
                "width": "Regular",
                "waistWidth": 24.6,
                "minWeight": 113,
                "maxWeight": 157
            },
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 24.9,
                "minWeight": 124,
                "maxWeight": 168
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 135,
                "maxWeight": 179
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 26.4,
                "minWeight": 159,
                "maxWeight": 203
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 148,
                "maxWeight": 192
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 172,
                "maxWeight": 217
            },
            {
                "length": 162,
                "width": "Wide",
                "waistWidth": 27,
                "minWeight": 186,
                "maxWeight": 230
            }
        ],

        "notes": (
            "The Bataleon Whatever Snowboard is the ultimate all-in-one quiver killer—built to handle whatever, wherever. From park laps and groomer carves to powder stashes, "
            "this board thrives in every condition with its perfect blend of freestyle playfulness and all-mountain control. Thanks to Triple Base Technology™ and a medium flex, it’s catch-free, floaty, and ready to adapt to your every move. "
            "If versatility is your vibe, the Whatever is your ride."
        )
    },
    {

        "name": "Evil Twin",
        "brand": "Bataleon",
        "gender": ["mens"],
        "price": "589.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100309164_1.png?v=1780606727",
                
        "styles": ["park", "all-mountain"],
        "skill": ["beginner", "intermediate", "advanced"],

        "terrain": ["groomers", "park"],
        "conditions": ["everything"],
        "feel": ["playful", "balanced"],
        "traits": ["butters", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "Camber",
        "flex": 5,

        "sizes": [
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 24.7,
                "minWeight": 124,
                "maxWeight": 168
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.0,
                "minWeight": 135,
                "maxWeight": 179
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 26.2,
                "minWeight": 159,
                "maxWeight": 203
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 148,
                "maxWeight": 192
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 157,
                "maxWeight": 201
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 172,
                "maxWeight": 217
            }
        ],
        "notes": "Our flagship twin tip, and for good reason. The Bataleon Evil Twin is the perfect go-anywhere, do-anything freestyle board for the entire mountain; take it to the jib zone, take it to the medium line, seek out every single sidehit on the mountain… it literally does it all. Purpose-built to give you everything you need in a park board, the Evil Twin features our 3D tips and tails, our patented Triple Base Technology design, a carbon-fiber SuperTube™ for pop and response, and super-durable, vibration-damping urethane FlexWalls™."
    },
    {

        "name": "Tornado X Beyond Medals",
        "brand": "Bataleon",
        "gender": ["mens"],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100404924_1.png?v=1792118160&width=800&height=800&crop=center",
                
        "styles": ["all-mountain", "freeride", "park"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "powder", "charger", "jumps"],

        "shape": "Directional-Twin",
        "profile": "Medium Camber",
        "flex": 8,

        "sizes": [
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 131,
                "maxWeight": 175
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 144,
                "maxWeight": 188
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 157,
                "maxWeight": 201
            },
            {
                "length": 160,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 177,
                "maxWeight": 221
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26.0,
                "minWeight": 170,
                "maxWeight": 214
            },
            {
                "length": 164,
                "width": "Wide",
                "waistWidth": 27.2,
                "minWeight": 195,
                "maxWeight": 239
            }
        ],
        "notes": (
            "Developed with pro rider Tor Lundström, the all-new Bataleon Tornado is built for advanced to expert-level snowboarders. This directional twin fuses freeride power with freestyle agility, featuring SideKick™ tips, designed to lift contact points for smoother carving and effortless powder float. "
            "At the same time, the MultiSync™ sidecut delivers elite edge hold on any terrain. At Tor’s request, we finished this model with a premium 7000-grade sintered base for maximum speed, making this quiver killer ready to beast in all conditions."
        ) 
    },
    
# Bataleon
    # Women Bataleon
    {
        "name": "Feelbetter",
        "brand": "Bataleon",
        "gender": "womens",
        "price": "489.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100309166_1.png?v=1780612053",

        "styles": ["park", "all-mountain"],
        "skill": ["beginner", "intermediate"],

        "terrain": ["groomers", "park"],
        "conditions": ["everything"],
        "feel": ["playful", "balanced"],
        "traits": ["soft", "butters", "rails", "jumps"],

        "shape": "Directional-Twin",
        "profile": "Medium Camber",
        "flex": 3,
        
        
        "sizes": [
            {
                "length": 138,
                "width": "Regular",
                "waistWidth": 23.4,
                "minWeight": 78,
                "maxWeight": 122
            },
            {
                "length": 140,
                "width": "Regular",
                "waistWidth": 23.6,
                "minWeight": 82,
                "maxWeight": 126
            },
            {
                "length": 143,
                "width": "Regular",
                "waistWidth": 23.8,
                "minWeight": 89,
                "maxWeight": 133
            },
            {
                "length": 146,
                "width": "Regular",
                "waistWidth": 24.0,
                "minWeight": 95,
                "maxWeight": 139
            },
            {
                "length": 149,
                "width": "Regular",
                "waistWidth": 24.2,
                "minWeight": 102,
                "maxWeight": 146 
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 24.4,
                "minWeight": 113,
                "maxWeight": 157
            },
        ],
        "notes": (
            "Built for ambitious women eager to level up, the Feelbetter snowboard is the ultimate all-mountain progression machine. "
            "It features a directional twin outline, an inviting flex pattern that boosts confidence, and Bataleon’s signature 3D shaping for a smooth, catch-free feel on any terrain. " 
            "Whether you’re cruising groomers or hitting your first park laps, this snowboard was designed to elevate your riding experience and put a smile on your face every time you strap in."
        )
    },
    {
        "name": "Push Up",
        "brand": "Bataleon",
        "gender": "womens",
        "price": "539.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100309165_1.png?v=1780611235",

        "styles": ["all-mountain", "park", "freeride"],
        "skill": ["beginner", "intermediate", "advanced"],

        "terrain": ["everything"],
        "conditions": ["everything"],
        "feel": ["playful", "responsive", "agro", "balanced"],
        "traits": ["mid", "butters", "jumps", "rails"],

        "shape": "Directional-Twin",
        "profile": "Medium Camber",
        "flex": 4,
        
        "sizes": [
            {
                "length": 138,
                "width": "Regular",
                "waistWidth": 23.4,
                "minWeight": 78,
                "maxWeight": 122
            },
            {
                "length": 140,
                "width": "Regular",
                "waistWidth": 23.6,
                "minWeight": 82,
                "maxWeight": 126
            },
            {
                "length": 143,
                "width": "Regular",
                "waistWidth": 23.8,
                "minWeight": 89,
                "maxWeight": 133
            },
            {
                "length": 146,
                "width": "Regular",
                "waistWidth": 24.0,
                "minWeight": 95,
                "maxWeight": 139
            },
            {
                "length": 149,
                "width": "Regular",
                "waistWidth": 24.2,
                "minWeight": 102,
                "maxWeight": 146
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 24.4,
                "minWeight": 113,
                "maxWeight": 157
            },
        ],

        "notes": (
        "The Push Up is a premium women’s snowboard engineered for ultimate versatility. Featuring advanced 3D shaping and a playful mid-soft flex, it effortlessly transitions from floating in deep powder to carving on fresh groomers. " 
        "Combine this with our Carbon SuperTubes™ to ensure a lively feel, and the Push Up is the advanced snowboarder’s ultimate companion to conquer the entire mountain, whether you’re weaving through trees, floating in deep snow, or hitting features."
        )  
    },

    # Capita
        # Mens
    {
        "name": "Sidewinder",
        "brand": "Capita",
        "gender": "mens",
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303362-ONE-2.png?v=1778612047",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "steeps", "off"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["responsive", "balanced"],
        "traits": ["mid", "stable", "carving", "jumps"],

        "shape": "Directional",
        "profile": "Alpine V3 Directional (Hybrid Camber)",
        "flex": 5.5,
        
        "sizes": [
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 120,
                "maxWeight": 180 
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 130,
                "maxWeight": 190 
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 145,
                "maxWeight": 205
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 155,
                "maxWeight": 215
            },
        ],

        "notes": (
            "Cut deep. Lay low. Lock in."
            "The Sidewinder is your resort missile, purpose-built for carving trenches with surgical precision. With a directional shape, powerful posi-camber profile, and a torsional flex tuned to respond. This board begs to be laid on edge—and rewards riders who know how to drive."
            "Whether you're railing corduroy at dawn or hunting groomers at dusk, the Sidewinder is your new tool for arc-making glory. Featuring a robust and dependable construction, the all-new Sidewinder proves that high performance and high value can coexist in a price-accessible carving machine." 
            "Elongated blend curves enable easy turn entry, while the tapered silhouette and articulated tail provide powerful exits—the Sidewinder will empower you to stalk the mountain and strike at will."
        )
    },
    {
        "name": "D.O.A.",
        "brand": "Capita",
        "gender": "mens",
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303361-ONE-1.png?v=1778605725",
        "image_wide": "https://www.sportsbasement.com/cdn/shop/files/100303377-ONE-1.png?v=1778607418",


        "styles": ["all-mountain", "park"],
        "skill": ["beginner", "intermediate", "advanced"],

        "terrain": ["groomers", "park", "everything"],
        "conditions": ["firm", "groomed", "slush"],
        "feel": ["playful", "balanced"],
        "traits": ["mid", "stable", "ice", "butter", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "Resort V1 + Flat Kick Tech (Hybrid Camber)",
        "flex": 5.5,

        "sizes": [
            {
                "length": 148,
                "width": "Regular",
                "waistWidth": 24.4,
                "minWeight": 90,
                "maxWeight": 150
            },
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 24.6,
                "minWeight": 100,
                "maxWeight": 150
            },
            {
                "length": 151,
                "width": "Wide",
                "waistWidth": 25.5,
                "minWeight": 110,
                "maxWeight": 150
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 110,
                "maxWeight": 150
            },
            {
                "length": 153,
                "width": "Wide",
                "waistWidth": 25.7,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 25.8,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.1,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 160,
                "maxWeight": 220
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.2,
                "minWeight": 160,
                "maxWeight": 220
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 180,
                "maxWeight": 240
            },
            {
                "length": 163,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 170,
                "maxWeight": 235
            },
            {
                "length": 164,
                "width": "Regular",
                "waistWidth": 26.1,
                "minWeight": 190,
                "maxWeight": 245
            },
        ],


        "notes": (
            "The Defenders of Awesome is so mind-bogglingly award-winning that if it entered the intergalactic snowboarding Olympics, it would effortlessly bag a gold in every parallel dimension. " 
            "It's not just our top-selling snowboard; it's the snowboard that doubles as a sentient being, offering sage advice on the meaning of snowboarding and the universe.The D.O.A. achieves its iconic and award-winning performance through a lightweight, durable, and poppy P2 Superlight™ Core. "
            "The D.O.A.’s Hybrid Holy-Sheet™ is directly interwoven with Carbon Boosters for a precise, featherweight construction."
        )
    },
    {
        "name": "Resort Twin",
        "brand": "Capita",
        "gender": "mens",
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303371-ONE.png?v=1779917790&width=800&height=800&crop=center", 


        "styles": ["park", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park"],
        "conditions": ["firm", "groomed", "slush"],
        "feel": ["playful", "responsive", "agro", "balanced"],
        "traits": ["mid", "stable", "ice", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "Resort V2 Directional + Flat Kick Tech (Hybrid Camber)",
        "flex": 5,

        
        "sizes": [
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 110,
                "maxWeight": 170
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 26.2,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 26.1,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 140,
                "maxWeight": 200
            },
        ],
        "notes": (
            "The Spring Break Resort Twin aligns the unique vibe of Spring Break tropical snowboarding with a proper twin freestyle shape aimed at the masses. "
            "With waist-widths more in-line with conventional freestyle and resort snowboards and an iconic twin silhouette respectful of its big brother, the S.B. Powder Twin, these are your everyday resort shreds for fans of Spring Break."
        )
    },
    {
        "name": "Kazu Kokubo Pro",
        "brand": "Capita",
        "gender": "mens",
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303369-ONE-1.png?v=1779749673",
        "image_wide": "https://www.sportsbasement.com/cdn/shop/files/100303359-ONE-1.png?v=1778597250",

        "terrain": ["groomers", "steep", "off"],
        "conditions": ["groomed", "powder"],
        "feel": ["agro", "responsive"],
        "traits": ["stiff", "stable", "powder", "jumps"],

        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "Directional",
        "profile": "Resort V3 Directional (Hybrid Camber)",
        "flex": 6.5,

        "sizes": [
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 100,
                "maxWeight": 150
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 100,
                "maxWeight": 160
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 110,
                "maxWeight": 170
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 164,
                "width": "Wide",
                "waistWidth": 26.9,
                "minWeight": 170,
                "maxWeight": 230
            },
        ],

        "notes": (
            "Fast and powerful, this is the switchblade of powder boards. The redesigned Kazu Kokubo Pro comes in a compact chassis with a powder nose and a slightly tapered tail, making this award-winning series quick and maneuverable. " 
            "This versatility is perfect for side-country powder mornings that transition to resort riding after you’ve tracked your secret stash. And, while it’s a lofty goal, this board is your first step towards trying to emulate Kazu’s legendary riding style." 
            "Quick and maneuverable, the Kazu Pro’s lightweight power and pop comes from its Panda Hover Core™, CarbonFlax™ Amplifiers and a HolySheet™ Tri/Bi fiberglass configuration. Upgraded for 2026, the Kazu Kokubo Pro is now powered by a tougher Hyper-Drive™ ADV XT base with factory-direct Moonshot Omni-Tune™."
        )
    },
    {
        "gender": "mens",
        "name": "Mercury",
        "brand": "Capita",
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303367-ONE-1.png?v=1778714939",
                
        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["everything", "firm", "groomed", "slush", "powder"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "powder", "jumps"],

        "shape": "Directional",
        "profile": "Resort V2 Directional + Flat Kick Tech",
        "flex": 6.5,

        "sizes": [
            {
                "length": 147,
                "width": "Regular",
                "waistWidth": 24.9,
                "minWeight": 80,
                "maxWeight": 140
            },
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 90,
                "maxWeight": 150
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 100,
                "maxWeight": 160
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 26.1,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 160,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Regular",
                "waistWidth": 26.1,
                "minWeight": 160,
                "maxWeight": 220
            },
            {
                "length": 162,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 150,
                "maxWeight": 210
            }
        ],

        "notes": (
            "The Mercury is your ticket to dominating every possible situation. This award-winning series is renowned for its remarkable all-terrain versatility, excelling in powder, kickers, side hits, and park laps. "
            "With this board at your disposal, you won't need to obsessively check the weather report because it's ready to handle any condition and terrain you throw its way. "
            "The Mercury is designed for power when you want it and float when you need it. Featuring a Hover Core™, CarbonFlax™ Amplifiers and a HolySheet™ Tri/Bi fiberglass configuration, the Mercury’s durability and ollie power reign supreme."
        )
    },
    {
        "name": "Matriarch",
        "brand": "Capita",
        "gender": "mens",
        "price": "729.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303365-ONE-1.png?v=1778648036",

        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "steep", "off"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "carving", "powder", "ice", "jumps"],

        "shape": "Directional",
        "profile": "Alpine V4 Directional (Traditional Camber)",
        "flex": 7,

        "sizes": [
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 160,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 161,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 150,
                "maxWeight": 210
            },
        ],


        "notes": (
            "Unlock aspirational precision and natural terrain flow with The Matriarch—a snowboard shaped by the mind of Torstein Horgmo. This directional cambered offering is built for riders who see the mountain not just for what it is, but for what it could be: a place where freestyle creativity meets the expanse of backcountry possibilities. " 
            "With explosive pop, dynamic control, and effortless float, The Matriarch thrives on natural features and diverse snowpack. From backcountry transitions to in-bound powder laps and variable all-mountain conditions, it blurs the line between instinct and intention—inviting riders to draw their own lines with power, style, and purpose. " 
            "Inspired by the transition from park to powder through a shared freestyle and freeriding mindset—The Matriarch provides the ability to slay the local park and stand confident at the drop-in at Natural Selection™. Introducing the new Transcend Core™ and Fairmat™ carbon amplifiers, this lightweight and agile chassis offers maximum control and versatility through varied conditions."
        )
    },
    {
        "name": "Black Snowboard of Death",
        "brand": "Capita",
        "gender": "mens",
        "price": "749.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303363-ONE-1.png?v=1778616675",

        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "steep", "off"],
        "conditions": ["firm", "groomed", "powder"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "carving", "charger", "ice"],

        "shape": "Directional",
        "profile": "Alpine V1 Directional + Flat Kick tech (Hybrid Camber)",
        "flex": 6.5,

        "sizes": [
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.4,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26.2,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 165,
                "width": "Wide",
                "waistWidth": 27,
                "minWeight": 160,
                "maxWeight": 220
            },
            {
                "length": 169,
                "width": "Wide",
                "waistWidth": 27.4,
                "minWeight": 170,
                "maxWeight": 230
            },
        ],

        "notes": (
            "The Black Snowboard of Death has achieved legendary status as an all-terrain slayer, boasting an impressive collection of accolades. Over the last 25 years, it has undergone constant evolution and modification in the relentless pursuit of perfection. The one constant amidst these changes has been its iconic name. "
            "Featuring a finely balanced directional shape and high-powered construction, this custom-designed rocketship offers exceptional control, enabling riders to elevate their skills and navigate varying terrain and changing conditions with confidence."

            "This iconic CAPiTA series is packed with technology—integrating a Thermopolymer Hover Core™ with Carbon Fleece Power Shields™ and Carbonflax™ Amplifiers for a high-powered construction which allows for incredible control."
        )
    },
    {
        "name": "Super D.O.A.",
        "brand": "Capita",
        "gender": "mens",
        "price": "799.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303359-ONE-1.png?v=1778597250",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers"],
        "conditions": ["groomed", "firm", "slush"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "ice", "jumps"],

        "shape": "True-Twin",
        "profile": "Resort V1 + Flat Kick Tech (Hybrid Camber)",
        "flex": 6,

        "sizes": [
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 110,
                "maxWeight": 150
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 26,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.2,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.4,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 160,
                "maxWeight": 220
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.6,
                "minWeight": 160,
                "maxWeight": 220
            },
            {
                "length": 163,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 170,
                "maxWeight": 230
            },
        ],

        "notes": (
            "This game-changing, turbocharged wonder of the slopes has absorbed the shaping and camber theory of one of the most beloved snowboards in the galaxy and cranked up the construction to do not panic levels."

            "Designed for the intermediate to advanced all-terrain resort rider seeking the award-winning geometry of the D.O.A. series in a lighter, more energetic, and responsive chassis, the SUPER D.O.A. isn't just any snowboard; it's a hyperdrive equipped, improbability-fueled snow-surfing machine that can help you go faster, and edge quicker."

            "Ultra-premium, lightweight, powerful and fast, the SUPER D.O.A. is built with a featherweight Hybrid HolySheet™ Tri/Tri SuperCarbon™ configuration combined with a HyperDrive™ ADV XT base with factory-direct Moonshot Omni-Tune™ taking this already coveted series to new heights. " 
            "Retaining award-winning perimeter geometry, the SUPER D.O.A. features an all-new Thermopolymer Starship Core with re-engineered 3D contouring, further enhancing its performance and versatility."
        )
    },
    {
        "name": "Mega Merc",
        "brand": "Capita",
        "gender": "mens",
        "price": "999.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303357-ONE-1.png?v=1778537175",

        "styles": ["all-mountain", "freeride"],
        "skill": ["advanced"],
                
        "terrain": ["groomers", "steep", "off"],
        "conditions": ["powder", "firm", "groomed"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "charger", "powder", "jumps"],

        "shape": "Directional",
        "profile": "Resort V2 Directional + Flat Kick Tech (Hybrid Camber)",
        "flex": 7,
        
        
        "sizes": [
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 100,
                "maxWeight": 160
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 26.1,
                "minWeight": 120,
                "maxWeight": 180
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 160,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Regular",
                "waistWidth": 26.1,
                "minWeight": 160,
                "maxWeight": 220
            },
        ],
        
        "notes": (
            "Behold! The consummate anytime, any-place, all-terrain, snow-slaying device; The MEGA MERC. Inspired by the on-slope versatility of the Mercury series, the MEGA MERC mimics its proven technical design lines while packing a powerful punch of serious construction upgrades. " 
            "Designed for power when you want it, and float when you need it, the MEGA MERC is the ultimate, ultra-premium, shred-anything snowboard you can trust to handle it all."

            "Ultralight and ultra-versatile, the Mega Merc harnesses its 3D Thermopolymer Starship Core™ with an all-new Hybrid Holy-Sheet™ Tri/Tri MEGACARBON™ configuration and MEGADRIVE™ XT base for unparalleled all-mountain performance."
        )
    },
    {
        # Identity
        "name": "Mega Death",
        "brand": "Capita",
        "gender": ["mens"],
        "price": "1,199.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303355-ONE-2.png?v=1778531228&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "freeride"],
        "skill": ["advanced"],

        "terrain": ["groomers", "steep", "off"],
        "conditions": ["firm", "groomed", "powder"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "carving", "charger", "powder", "ice"],

        "shape": "Directional",
        "profile": "Alpine V1 Directional + Flat Kick Tech (Hybrid Camber)",
        "flex": 6.5,

        # Sizing
        "sizes": [
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 130,
                "maxWeight": 190
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.4,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26.2,
                "minWeight": 150,
                "maxWeight": 210
            },
            {
                "length": 165,
                "width": "Wide",
                "waistWidth": 27,
                "minWeight": 160,
                "maxWeight": 220
            },
            {
                "length": 169,
                "width": "Wide",
                "waistWidth": 27.4,
                "minWeight": 170,
                "maxWeight": 230
            },
        ],

        "notes": (
            "Inspired by the legacy of the Black Snowboard of Death, yet custom designed for an unmatched ultralight and powerful performing ride, we present the MEGA DEATH — a high-end, high-tech freeride machine unlike anything else. " 
            "The MEGA DEATH is quite simply the board that everyone wants, but not everyone will get to have. A truly versatile, high-performance freeride machine – ready to charge anything you dare point down."

            "The Mega Death is a series unlike anything else. Ultra-premium and ultra-featherweight, this series features the pinnacle of technical advancements from The MotherShip™. " 
            "This beast of a board will propel you to unimaginable speeds with its Thermopolymer Starship Core™ wrapped in Pure Megacarbon™ and MEGADRIVE™ XT base with factory-direct Moonshot Omni Tune™ stone grind."
       )
    },

    # United Shapes (25/26 images)
    {
        "name": "Horizon",
        "brand": "United Shapes",
        "gender": "mens",
        "price": "699.00",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100295818_1.png?v=1766423862",

        "styles": ["all-mountain", "freeride", "park"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder",],
        "feel": ["playful", "responsive", "balanced"],
        "traits": ["mid", "powder", "butters", "rails", "jumps"],

        "shape": "Directional",
        "profile": "Traditional Camber + early rise nose",
        "flex": 5,

        "sizes": [
            {
                "length": 147,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 100,
                "maxWeight": 170
            },
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 120,
                "maxWeight": 190
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 120,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 140,
                "maxWeight": 220
            },
            {
                "length": 163,
                "width": "Wide",
                "waistWidth": 27,
                "minWeight": 170,
                "maxWeight": 260
            },
        ],

        "notes": "For those who like simple. Any board from the United Shapes line comes with matte top sheet. This board is for those who want to do everything, this board has no limits. "
                 "Not to mention the tortional flex this board has allows for quick response."
    },
    {
        "name": "Cadet",
        "brand": "United Shapes",
        "gender": "mens",
        "price": "799.00",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100295816_1.png?v=1766425330",

        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "carving", "powder", "ice", "jumps"],

        "shape": "Directional",
        "profile": "Traditional Camber + early rise nose",
        "flex": 8,

        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 100,
                "maxWeight": 170
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 120,
                "maxWeight": 190
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 120,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 140,
                "maxWeight": 220
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26.3,
                "minWeight": 170,
                "maxWeight": 260
            },
        ],

        "notes": "This board is so amazing at everything, looking for something that does everything this is the one (We had a customer heli ride in this). The stiffness on this board "
                 "allows it to be stable at high speeds, the edge control is instant this board wants to move."
    },
    {
        "name": "Deep Reach",
        "brand": "United Shapes",
        "gender": "mens",
        "price": "799.00",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100311644-ONE-1.png?v=1784907685",

        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "steep", "off"],
        "conditions": ["firm", "groomed", "powder"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "carving", "powder"],

        "shape": "Directional Volume Shape",
        "profile": "Directional Tapered",
        "flex": 7,

        "sizes": [
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 26.3,
                "minWeight": 100,
                "maxWeight": 170
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 26.6,
                "minWeight": 120,
                "maxWeight": 190
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 26.9,
                "minWeight": 120,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 27.2,
                "minWeight": 140,
                "maxWeight": 220
            },
        ],

        "notes": "The Deep Reach is amazing at holding edges, and carving really fun on those powder days."
    },


    # Lib Tech
    {
        "gender": "mens",
        "name": "Skate Banana",
        "brand": "Lib Tech",
        "styles": ["freestyle"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5,
        "lengths": [144, 147, 150, 153, 156, 159, 162],
        "price": "579.99",
        "image": "",
        "notes": ""
    },
    
    # Orca's
    {
        "gender": "mens",
        "name": "Golden Orca",
        "brand": "Lib Tech",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 7,
        "lengths": [144, 147, 150, 153, 156, 159, 162],
        "price": "849.99",
        "image": "",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "T.rice Orca II",
        "brand": "Lib Tech",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 7,
        "lengths": [144, 147, 150, 153, 156, 159, 162],
        "price": "749",
        "image": "",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Apex Orca II",
        "brand": "Lib Tech",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 7,
        "lengths": [144, 147, 150, 153, 156, 159, 162],
        "price": "1,299.99",
        "image": "",
        "notes": ""
    },
    
    # Look over these some more since lib is confusing.
    {
        "gender": "mens",
        "name": "Skunk Ape",
        "brand": "Lib Tech",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 7,
        "lengths": [144, 147, 150, 153, 156, 159, 162],
        "price": "699.99",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100403296_1.png?v=1789826315",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Skunk Ape Camber",
        "brand": "Lib Tech",
        "styles": ["park"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 7,
        "lengths": [144, 147, 150, 153, 156, 159, 162],
        "price": "699.99",
        "image": "https://www.lib-tech.com/media/catalog/product/cache/bd322120d976889db2881a06b8dbba23/2/0/2026-2027-Lib-Tech-Trice-ORCA-II-Snowboard-2400x2400.jpg",
        "notes": "Directonal board that does everything from groomers down to powder, this is an everday board that you cannot get enough from."
    },
    {
        "gender": "mens",
        "name": "DPR",
        "brand": "Lib Tech",
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 6,
        "lengths": [144, 148, 152, 156, 160],
        "price": "499",
        "image": "https://www.lib-tech.com/media/catalog/product/cache/bd322120d976889db2881a06b8dbba23/2/0/2025-2026-Lib-Tech-dPr-Snowboard.jpg",
        "notes": "The price tag this has is insane for a board that can do anything the price justifies it. There are boards that feel the exact same for way more."
    },
    {
        "gender": "mens",
        "name": "T.rice Pro",
        "brand": "Lib Tech",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 7,
        "lengths": [144, 147, 150, 153, 156, 159, 162],
        "price": "749",
        "image": "https://www.lib-tech.com/media/catalog/product/cache/bd322120d976889db2881a06b8dbba23/2/0/2026-2027-Lib-Tech-Trice-ORCA-II-Snowboard-2400x2400.jpg",
        "notes": "Directonal board that does everything from groomers down to powder, this is an everday board that you cannot get enough from."
    },

    # Salomon (26/27 images)
    
    # NB
    {
        "gender": "mens",
        "name": "Sleepwalker",
        "brand": "Salomon",
        "styles": ["park"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5,
        "lengths": [148, 151, 153, 155, 158],
        "price": "449",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100287400_1.png?v=1746804963",
        "notes": "True twin that is ready for any rails, this board is mid stiff great entry level board into the sport as well"
    },
    {
        "gender": "mens",
        "name": "Huck Knife",
        "brand": "Salomon",
        "styles": ["park"],
        "skill": ["intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 6,
        "lengths": [148, 151, 153, 155, 158],
        "price": "579.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303307_1.png?v=1778699861",
        "notes": "True twin that is ready for any rails, this board is mid stiff great entry level board into the sport as well"
    },
    {
        "gender": "mens",
        "name": "Huck Knife Pro",
        "brand": "Salomon",
        "styles": ["park"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 7,
        "lengths": [138, 143, 147, 151, 153, 155, 158],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303306_1.png?v=1778699095",
        "notes": "True twin that is ready for any rails, this board is mid stiff great entry level board into the sport as well"
    },
    {
        "gender": "mens",
        "name": "Abstract",
        "brand": "Salomon",
        "styles": ["park"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5,
        "lengths": [138, 143, 147, 151, 153, 155, 158],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303308_1.png?v=1778710493",
        "notes": "True twin that is ready for any rails, this board is mid stiff great entry level board into the sport as well"
    },
    {
        "gender": "mens",
        "name": "Assasin",
        "brand": "Salomon",
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 4,
        "lengths": [144, 148, 152, 156, 160],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303301_1.png?v=1778690327",
        "notes": "Matte color to avoid having a shark or a bannana printed on your board, a niche board that holds a lot of fun."
    },
    {
        "gender": "mens",
        "name": "Assasin Pro",
        "brand": "Salomon",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 4,
        "lengths": [144, 148, 152, 156, 160],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303300_1.png?v=1778689126",
        "notes": "."
    },
    {
        "gender": "mens",
        "name": "Craft",
        "brand": "Salomon",
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 4,
        "lengths": [150, 153, 155, 157, 158, 160, 162],
        "price": "479.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303303_1.png?v=1778697728",
        "notes": "."
    },
    {
        "gender": "mens",
        "name": "Dancehaul",
        "brand": "Salomon",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 4,
        "lengths": [144, 148, 152, 156, 160],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303302_1.png?v=1778697239",
        "notes": "."
    },

    # Jones (26/27 images)
    {
        "gender": ["mens"],
        "name": "Rally Cat",
        "brand": "Jones",
        "styles": ["park", "all-mountain"],
        "skill": ["beginner", "intermediate"],
        "shape": "directional-twin",
        "flex": 4,
        "lengths": [151, 154, 156, 158, 161],
        "wide_lengths": [155, 159, 162],
        "price": "499.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308722_1.png?v=1779469529",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Frontier 2.0",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["beginner", "intermediate"],
        "shape": "directional",
        "flex": 4,
        "lengths": [150, 153, 156, 159, 162, 165],
        "wide_lengths": [155, 158, 161, 164, 167],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308719_1.png?v=1779463769",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Storm Wolf",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [154, 158, 162],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308712_1.png?v=1779401974",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Storm Chaser",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["advanced"],
        "shape": "directional",
        "flex": 6,
        "lengths": [142, 147, 152, 157],
        "price": "729.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308711_1.png?v=1779399040",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Free Carver 6000",
        "brand": "Jones",
        "styles": ["carving"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 6,
        "lengths": [150, 154, 158, 162],
        "wide_lengths": [150, 154, 158],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308715_1.png?v=1779405784",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Free Carver 9000",
        "brand": "Jones",
        "styles": ["carving"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [152, 156, 160, 164],
        "wide_lengths": [152, 156],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308733_1.png?v=1779406817",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Howler",
        "brand": "Jones",
        "styles": ["freeride", "park"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [152, 155, 158, 161, 164],
        "wide_lengths": [157, 160, 163],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308718_1.png?v=1779462047",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Mountain Twin Pro",
        "brand": "Jones",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 8,
        "lengths": [154, 157, 160, 163],
        "wide_lengths": [156, 159, 162, 165],
        "price": "729.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308720_1.png?v=1779466234",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Hovercraft 2.0",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 6,
        "lengths": [144, 148, 152, 156, 160, 164],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100291901.Hovercraft2.0.1.png?v=1766013699",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Stratos",
        "brand": "Jones",
        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 6,
        "lengths": [149, 153, 156, 159, 162],
        "wide_lengths": [154, 158, 161, 164],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100291897.Stratos.1.png?v=1766000848",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Flagship",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [151, 154, 158, 161, 164, 167, 172],
        "wide_lengths": [156, 159, 162, 165, 169],
        "price": "749.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308717_1.png?v=1779458790",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Flagship pro",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["advanced"],
        "shape": "directional",
        "flex": 10,
        "lengths": [154, 158, 161, 164],
        "wide_lengths": [159, 162, 165],
        "price": "949.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308716_1.png?v=1779460684",
        "notes": "."
    },

    # WOMENS JONES OPTIONS
    {
        "gender": ["womens"],
        "name": "Howler",
        "brand": "Jones",
        "styles": ["freeride", "park"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [142, 145, 148, 151],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308726_1.png?v=1779488948",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Rally Cat",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 4,
        "lengths": [139, 142, 145, 148, 151, 154],
        "price": "499.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308730_1.png?v=1779747357",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Twin Sister",
        "brand": "Jones",
        "styles": ["freeride", "all-mountain", "park"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 6,
        "lengths": [140, 143, 146, 149, 152, 155],
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308729_1.png?v=1779748198",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Stratos",
        "brand": "Jones",
        "styles": ["freeride", "carving"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 7,
        "lengths": [154, 158, 161, 164],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308726_1.png?v=1779488948",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Dream Weaver 2.0",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["beginner", "intermediate"],
        "shape": "directional",
        "flex": 4,
        "lengths": [139, 142, 145, 148, 151, 154],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308727_1.png?v=1779489749",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Airheart 2.0",
        "brand": "Jones",
        "styles": ["all-mountain", "park"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [143, 146, 149, 152, 155],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100291911.WsAirheart2.1.png?v=1765996662",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Flagship",
        "brand": "Jones",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [143, 146, 149, 152, 155],
        "price": "749.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308725_1.png?v=1779487050",
        "notes": "."
    },
    
    # Burton
    {
        "gender": ["mens"],
        "name": "Family Tree Hometown Hero Earth",
        "brand": "Burton",
        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 6,
        "lengths": [144, 148, 152, 156, 160],
        "wide_lengths": [156, 160, 165],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304029_ERTH_1.png?v=1781281322",
        "notes": "."
    },
    {
        "gender": ["mens", "womens"],
        "name": "Process Good Dog",
        "brand": "Burton",
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate"],
        "shape": "true-twin",
        "flex": 3,
        "lengths": [143, 146, 149, 152, 155, 157, 159, 162],
        "wide_lengths": [152, 155, 157, 159, 162, 165],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304034_GDDG_1.png?v=1781291799",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Good Company Alien",
        "brand": "Burton",
        "styles": ["park"],
        "skill": ["Intermediate", "advanceed"],
        "shape": "true-twin",
        "flex": 4,
        "lengths": [148, 152, 155, 159],
        "wide_lengths": [155, 159],
        "price": "449.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304031_ALN_1.png?v=1781286322",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Custom Camber Faded",
        "brand": "Burton",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 7,
        "lengths": [150, 154, 165, 158, 162],
        "wide_lengths": [154, 158, 162, 166],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100286226_FDD_1.png?v=1781201022",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Custom X",
        "brand": "Burton",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [150, 154, 165, 158, 162],
        "wide_lengths": [154, 158, 162, 166],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304033_ETCH_1.png?v=1781288203",
        "notes": "."
    },
    {
        "gender": ["mens", "womens"],
        "name": "Spellbinder",
        "brand": "Burton",
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate"],
        "shape": "directional",
        "flex": 3,
        "lengths": [139, 144, 147, 150, 153, 156, 158],
        "wide_lengths": [156, 159, 162, 165],
        "price": "449.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304030_SPNT_1.png?v=1781282768",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Cultivator",
        "brand": "Burton",
        "styles": ["all-mountain", "park"],
        "skill": ["beginner"],
        "shape": "true-twin",
        "flex": 2,
        "lengths": [145, 150, 155, 160],
        "wide_lengths": [155, 160],
        "price": "399.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304032_DMST_1.png?v=1781279864",
        "notes": "."
    },
    {
        "gender": ["mens"],
        "name": "Process Bad Dog",
        "brand": "Burton",
        "styles": ["all-mountain", "park"],
        "skill": ["intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 4,
        "lengths": [143, 146, 149, 152, 155, 158, 159, 162],
        "wide_lengths": [152, 155, 157, 159, 162, 165],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304034_BDDG_1.png?v=1781291847",
        "notes": "."
    },
    # Read this one in store
    {
        "gender": ["womens"],
        "name": "Womens Yeasayer Camber",
        "brand": "Burton",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 4,
        "lengths": [140, 144, 148, 152],
        "price": "529.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304036_PAWS_1.png?v=1781566581",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Womens Feelgood",
        "brand": "Burton",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 6,
        "lengths": [142, 146, 149, 152],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304035_TTRP_1.png?v=1781565321",
        "notes": "."
    },
    {
        "gender": ["womens"],
        "name": "Womens Feelgood Flying V",
        "brand": "Burton",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 5,
        "lengths": [142, 146, 149, 152],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100286228_FTRK_1.png?v=1750432453",
        "notes": "."
    },
    {
        # Identity
        "name": "",
        "brand": "",
        "gender": [""],
        "price": "",
        "image": "",

        # Riding Style
        "styles": [""],
        "skill": [""],

        # Riding Characteristics
        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "",
        "profile": "",
        "flex": ,

        # Sizing
        "sizes": [
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
        ],

        "notes": (
       )
    }
    {
        # Identity
        "name": "",
        "brand": "",
        "gender": [""],
        "price": "",
        "image": "",

        # Riding Style
        "styles": [""],
        "skill": [""],

        # Riding Characteristics
        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "",
        "profile": "",
        "flex": ,

        # Sizing
        "sizes": [
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
        ],

        "notes": (
       )
    }
    {
        "gender": ["womens"],
        "name": "Cultivator",
        "brand": "Burton",
        "styles": ["all-mountain", "park"],
        "skill": ["beginner"],
        "shape": "true-twin",
        "flex": 2,
        "lengths": [135, 140, 145, 150, 155, 160],
        "wide_lengths": [155, 160, 165],
        "price": "399.95",
        "image": "https://www.burton.com/cdn/shop/files/311741148Q_1.webp?v=1783957378&width=620",
        "notes": "."
    }
]