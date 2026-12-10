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
        "name": "Object",
        "brand": "United Shapes",
        "gender": ["mens", "womens"],
        "price": "579.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100311646-ONE-1.png?v=1784923822&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "park"],
        "skill": ["intermediate", "advanced"],

        # Riding Characteristics
        "terrain": ["groomers", "park"],
        "conditions": ["firm", "groomed", "slush"],
        "feel": ["playful", "balanced"],
        "traits": ["mid", "stable", "butter", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "Camber",
        "flex": 5,

        # Sizing
        "sizes": [
            {
                "length": 148,
                "width": "Regular",
                "waistWidth": 24.5,
                "minWeight": 100,
                "maxWeight": 170
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 24.9,
                "minWeight": 120,
                "maxWeight": 190
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 120,
                "maxWeight": 200
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 140,
                "maxWeight": 220
            },
        ],

        "notes": (
            "Designed for riders who want freestyle freedom without giving up stability, edge hold, or confidence outside the park. The Object is balanced, poppy, and ready to turn the whole mountain into a feature."
       )
    },
    {
        "name": "Horizon",
        "brand": "United Shapes",
        "gender": ["mens", "womens"],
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
        "gender": ["womens", "mens"],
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
        "gender": ["womens", "mens"],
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
        "name": "DPR",
        "brand": "Lib Tech",
        "gender": "mens",
        "price": "499",
        "image": "https://www.lib-tech.com/media/catalog/product/cache/bd322120d976889db2881a06b8dbba23/2/0/2025-2026-Lib-Tech-dPr-Snowboard.jpg",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["playful", "responsive", "agro", "balanced"],
        "traits": ["mid", "stable", "powder", "ice", "butters", "rails", "jumps"],

        "shape": "Directional-Twin",
        "profile": "Early Rise Directional Camber",
        "flex": 5-6,

        "sizes": [
            {
                "length": 147,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 50,
                "maxWeight": 220
            },
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 60,
                "maxWeight": 200
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 80,
                "maxWeight": 200
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 85,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 90,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 95,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 110,
                "maxWeight": 220
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 115,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 115,
                "maxWeight": 200
            },
        ],

        "notes": (
            "The DPR is a developmental project realized. Lib Co-founder Pete Saari and crew spent 10 years developing the Double Dip to freestyle perfection. The DPR takes all of those sidecut, shape, profile and geometry refinements and learnings and applies them to an all new directional freestyle resort minded dream stick. " 
            "The DPR is focused on making the most of your local resort terrain every day with an eye on agile trenched carving, trick progression, switch landings and ripping pow days when they come your way. The early rise nose is forgiving, initiates turns effortlessly and floats pow. A mild camber brings the board to life and adds powerful pop in the tail. " 
            "A radial sidecut with mini-mag and equal nose and tail widths make this a very user friendly freestyle stick in the park or blasting side hits. Handcrafted at Mervin, this is a fine tuned, well built modern classic, ready to take and make the most out of every turn, hit and line on the mountain all season long..."
        )
    },
    {
        "name": "Cold Brew",
        "brand": "Lib Tech",
        "gender": ["mens"],
        "price": "549.99",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100403295_1.png?v=1789827958&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "freeride"],
        "skill": ["beginner", "intermediate"],

        # Riding Characteristics
        "terrain": ["groomers", "steep", "off"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["responsive", "balanced"],
        "traits": ["mid", "stable", "powder", "ice"],

        "shape": "Directional",
        "profile": "Hybrid Directional C2",
        "flex": 5-7,

        # Sizing
        "sizes": [
            {
                "length": 149,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": 85,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 90,
                "maxWeight": 200
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 95,
                "maxWeight": 200
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 26.6,
                "minWeight": 100,
                "maxWeight": 200
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 26.2,
                "minWeight": 100,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 100,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 26.3,
                "minWeight": 110,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Regular",
                "waistWidth": 26.5,
                "minWeight": 110,
                "maxWeight": 200
            },
            {
                "length": 163,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 120,
                "maxWeight": 200
            },
        ],

        "notes": (
            "A directional all terrain freeride focused but freestyle ready design that includes a floaty directional nose that reduces fatigue and maximizes fun in pow and crud. A new updated tail shape. " 
            "Near mid-wide widths and Magne-Traction® serrated edge technology for incredible hold, toe drag free carving and improved float. Built with a long lasting FSC® certified eco core and low maintenance eco sublimated base this board is absolutely brewed to perfection."
       )
    },
    {
        "name": "Skate Banana",
        "brand": "Lib Tech",
        "gender": ["mens"],
        "price": "579.99",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100403292_1.png?v=1789771671&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "park"],
        "skill": ["beginner", "intermediate"],

        # Riding Characteristics
        "terrain": ["groomers", "park", "steep"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["playful", "responsive", "balanced"],
        "traits": ["mid", "stable", "powder", "ice", "butters", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "Original Banana Hybrid",
        "flex": 5-6,

        # Sizing
        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 65,
                "maxWeight": 200
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 70,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Wide",
                "waistWidth": 26.1,
                "minWeight": 75,
                "maxWeight": 200
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 75,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 80,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 80,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 85,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 85,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 90,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Since we launched it, the Skate Banana has won countless contests, awards, stacked NBD clips, prevented over 15000 scorpions, inspired countless imitation variations and miles of smiles."

            "If you are new to the game, the skate banana is the most fun, user friendly, resort minded, ATV freestyle board ever to hit the slopes. Our 20 year model stays true to the original revolutionary award winning “Banana Tech” rocker/camber hybrid contour that redefined modern snowboard design. This fun, easy to ride, high performance dream stick rips hardpack, carves ice, jibs, and floats effortlessly in powder."
            "Loaded with features like an FSC® certified Aspen/Paulownia core, sintered knife cut base, Magne-Traction® serrated edges, this is the perfect board to progress on whether you are just getting started, know the game and love good times or are a pro like Brandon Reis stacking clips."
       )
    },
    {
        "name": "T.Rice Pro",
        "brand": "Lib Tech",
        "gender": "mens",
        "price": "699.99",
        "image": "https://www.lib-tech.com/media/catalog/product/cache/bd322120d976889db2881a06b8dbba23/2/0/2026-2027-Lib-Tech-Trice-ORCA-II-Snowboard-2400x2400.jpg",
        
        "styles": ["all-mountain", "park", "freeride"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["playful", "responsive", "agro", "balanced"],
        "traits": ["mid", "stable", "carving", "charger", "powder", "ice", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "Hybrid C2",
        "flex": 6-7,

        "sizes": [
            {
                "length": 148,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 75,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 100,
                "maxWeight": 200
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 110,
                "maxWeight": 200
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 120,
                "maxWeight": 200
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 125,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 125,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 130,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 135,
                "maxWeight": 200
            },
            {
                "length": 164,
                "width": "Regular",
                "waistWidth": 26.2,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 164,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 145,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Travis’ favorite Jackson Hole designed / globally tested and newly updated twin shape in lightweight, long lasting, environmentally friendly, powerful HP construction. The T.Rice Pro HP is a versatile stick that will allow you to push your limits anywhere on the mountain and is still playful enough to be your daily driver. The perfect resort snowboard from the world’s best snowboarder."
        )
    },
    {
        "name": "Skunk Ape",
        "brand": "Lib Tech",
        "gender": "mens",
        "price": "699.99",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100403296_1.png?v=1789826315",

        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["balanced"],
        "traits": ["stiff", "stable", "powder", "ice"],

        "shape": "Directional-Twin",
        "profile": "Hybrid Directional C2x",
        "flex": 7,

        "sizes": [
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 145,
                "maxWeight": 200
            },
            {
                "length": 163,
                "width": "Ultra Wide",
                "waistWidth": 28,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 165,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 145,
                "maxWeight": 200
            },
            {
                "length": 169,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 170,
                "width": "Ultra Wide",
                "waistWidth": 28.5,
                "minWeight": 160,
                "maxWeight": 200
            },
            {
                "length": 173,
                "width": "Ultra Wide",
                "waistWidth": 28.5,
                "minWeight": 170,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Our experiMENTAL Division’s big guy “dream board” project gets a nose job! Constant testing and refinement by Trevor Phillips, Krush Kulesza, Neil Green and Kurt Jensen make this the best larger gentlemen’s power freestyle stick on the planet. " 
            "A slightly more relaxed longer nose shape for pow float. This ape is absolutely resort ready... hit the rails or put it on rail and trench, your toes won’t drag but your knuckles might. Built in ultra-light HP construction for easy on the front foot chair rides."
        )
    },
    {
        "name": "Skunk Ape Camber",
        "brand": "Lib Tech",
        "gender": "mens",
        "price": "699.99",
        "image": "https://www.lib-tech.com/media/catalog/product/cache/bd322120d976889db2881a06b8dbba23/2/0/2026-2027-Lib-Tech-Trice-ORCA-II-Snowboard-2400x2400.jpg",

        "styles": ["all-mountain", "park"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off"],
        "conditions": ["firm", "groomed", "powder", "slush"],
        "feel": ["balanced"],
        "traits": ["stiff", "Stable", "powder", "ice"],

        "shape": "Directional-Twin",
        "profile": "Traditional Camber",
        "flex": 7,

        "sizes": [
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 145,
                "maxWeight": 200
            },
            {
                "length": 163,
                "width": "Ultra Wide",
                "waistWidth": 28,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 165,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 145,
                "maxWeight": 200
            },
            {
                "length": 169,
                "width": "Wide",
                "waistWidth": 26.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 170,
                "width": "Ultra Wide",
                "waistWidth": 28.5,
                "minWeight": 160,
                "maxWeight": 200
            },
            {
                "length": 173,
                "width": "Ultra Wide",
                "waistWidth": 28.5,
                "minWeight": 170,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Our experiMENTAL Division’s big guy “dream board” IN CAMBER! Constant testing and refinement by Trevor Phillips, Krush Kulesza, Neil Green and Kurt Jensen make this the best larger gentlemen’s power freestyle stick on the planet. A slightly more relaxed longer nose shape for pow float. " 
            "This ape is absolutely resort ready... hit the rails or put it on rail and trench, your toes won’t drag but your knuckles might. Built in ultra-light HP construction for easy on the front foot chair rides."
        )
    },
    {
        "name": "Golden Orca",
        "brand": "Lib Tech",
        "gender": "mens",
        "price": "849.99",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100403300_1.png?v=1789832406&width=800&height=800&crop=center",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off"],
        "conditions": ["firm", "groomed", "powder", "slush"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "charger", "powder", "ice", "jumps"],

        "shape": "Directional",
        "profile": "Hybrid Directional C2x",
        "flex": 7-8,

        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 130,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 26.3,
                "minWeight": 145,
                "maxWeight": 200
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 26.4,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 26.5,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 26.6,
                "minWeight": 155,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Regular",
                "waistWidth": 26.6,
                "minWeight": 155,
                "maxWeight": 200
            },
            {
                "length": 164,
                "width": "Regular",
                "waistWidth": 26.8,
                "minWeight": 155,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Natural Selection winning power predator in both directions. Travis took his Orca learnings and merged them with his elite high performance snowboard world freestyle tour dreams to come up with this supreme Orca freestyle evolution. "
            "The long floaty Orca nose loves pow. A directional C2 contour rips resort, trenches hardpack carves and blasts off mountainous side hits. A brand new long floaty switch friendly power kink tail rides short powerful and poppy on hardpack but  floats like a dream through switch freestyle takeoffs and landings. " 
            "The beloved Orca merges with magical T. Rice Pro and manifests a golden power beast."

            "VOLUME SHIFTED, RIDE THIS BOARD 1-3 CM SHORTER THAN YOUR NORMAL BOARD."
        )
    },
    {
        "name": "T.rice Orca II",
        "brand": "Lib Tech",
        "gender": "mens",
        "price": "749.99",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100403299_1.png?v=1789833576&width=800&height=800&crop=center",

        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "Directional",
        "profile": "Orca Directional C2x",
        "flex": 7,

        "sizes": [
            {
                "length": 138,
                "width": "Regular",
                "waistWidth": 24.7,
                "minWeight": 90,
                "maxWeight": 200
            },
            {
                "length": 144,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 100,
                "maxWeight": 200
            },
            {
                "length": 147,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 110,
                "maxWeight": 200
            },
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 120,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 26.7,
                "minWeight": 130,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 26.7,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 26.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26.9,
                "minWeight": 160,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Not your gutless fish. Travis has juiced up this Jackson Hole resort slasher into an apex all terrain tech shred predator. A long floaty nose combined with a powerful poppy contact maximizing short radius “Whale Tail Technology”. " 
            "A tight 7m trench gouging sidecut. Wide enough to allow you to really put it on a hardpack rail with no toe drag and float pillows like a dream but still narrow enough to be your daily driver all season long. Take it to AK, drop BC pillow stacks or blow minds at the home resort all season. A mammal to eat all fish. TR. Award winning!"

            "VOLUME SHIFTED, RIDE THIS BOARD 3-6 CM SHORTER THAN YOUR NORMAL BOARD."
        )
    },
    {
        "name": "Apex Orca II",
        "brand": "Lib Tech",
        "gender": "mens",
        "price": "1,299.99",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100403301_1.png?v=1789829629&width=800&height=800&crop=center",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "steep", "off"],
        "conditions": ["firm", "groomed", "powder"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "charger", "powder", "jumps"],

        "shape": "Directional",
        "profile": "Orca Directional C2x",
        "flex": 7,

        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 130,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 26.7,
                "minWeight": 140,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 26.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 26.7,
                "minWeight": 155,
                "maxWeight": 200
            },
        ],

        "notes": (
            "New! The ultimate apex Natural Selection winning, pow pillow blasting directional snowboard in pinnacle apex “Techno Pop” carbon technology performance construction. Travis took his beloved Orca and merged it with his elite high performance snowboard world freestyle tour dreams and multiplied them by Mike Olson’s technical composite wizardry to come up with this ultralight supreme Orca freestyle evolution. " 
            "The long floaty Orca nose loves pow. A directional C2 contour rips resort, trenches hardpack, carves and blasts off mountainous side hits. The Orca’s unique powerful short radius camber tail provides power and control and maximum mobility and control in tight, steep technical terrain. Unidirectional carbon over 30° carbon mega X over magnesium fiber bands wrapping a recycled PET plastic bottles, Paulownia, and FSC® certified Aspen core. " 
            "Eco sublimated bio beans top and rugged, fast sintered base. All this and the elimination of swing weight with new “Anti Matter” 3-D tips and tails... Our favorite twin power fish snowboard just went bionic."

            "VOLUME SHIFTED, RIDE THIS BOARD 3-6 CM SHORTER THAN YOUR NORMAL BOARD."
        )
    },

    # Salomon (26/27 images)
    {
        "name": "Craft",
        "brand": "Salomon",
        "gender": "mens",
        "price": "479.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303303_1.png?v=1778697728",

        "styles": ["all-mountain", "freeride", "park"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off"],
        "conditions": ["firm", "groomed", "powder", "slush"],
        "feel": ["playful", "balanced"],
        "traits": ["soft", "stable", "powder", "butter", "rails", "jumps"],

        "shape": "Directional-Twin",
        "profile": "Rock Out Camber",
        "flex": 4,

        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 160,
                "width": "Wide",
                "waistWidth": 26.4,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Wide",
                "waistWidth": 26.6,
                "minWeight": 150,
                "maxWeight": 200
            },
        ],

        "notes": (
            "The Craft is a “do-it-all” freestyle board loaded with value for a wide variety of riding styles. This directional twin features cork sidewalls for dampening and a versatile all mountain shape, inherited from the Assassin, with Rock Out Camber to provide a freestyle feeling underfoot, easy turn initiation and effortless float in deep snow."
        )
    },
    {
        "name": "Abstract",
        "brand": "Salomon",
        "gender": ["womens", "mens"],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303308_1.png?v=1778710493",

        "styles": ["park"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park"],
        "conditions": ["firm", "groomed", "slush"],
        "feel": ["playful"],
        "traits": ["soft", "butters", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "Rock Out Camber",
        "flex": 4,

        "sizes": [
            {
                "length": 138,
                "width": "Regular",
                "waistWidth": 23.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 143,
                "width": "Regular",
                "waistWidth": 24,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 147,
                "width": "Regular",
                "waistWidth": 24.2,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 24.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 155,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 25.9,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.2,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26.2,
                "minWeight": 150,
                "maxWeight": 200
            },
        ],

        "notes": (
            "The Abstract is a consolidation of years of freestyle board development and team feedback, designed to remove limitations on style and expression. Loaded with features, this mid-flexing unisex board is equipped with our most popular camber profile and sidecut pairing for versatility, pop, and playfulness in the park, streets, or wherever you ride."
        )
    },
    {
        "name": "Dancehaul",
        "brand": "Salomon",
        "gender": ["mens", "womens"],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303302_1.png?v=1778697239",

        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["playful", "responsive", "agro", "balanced"],
        "traits": ["mid", "stable", "carving", "charger", "powder", "rails", "jumps"],

        "shape": "Volume Shifted Directional",
        "profile": "Rock Out Camber",
        "flex": 5,

        "sizes": [
            {
                "length": 139,
                "width": "Regular",
                "waistWidth": 24.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 147,
                "width": "Regular",
                "waistWidth": 24.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 26.4,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 26.6,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 26.9,
                "minWeight": 150,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Turn up for the Dancehaul. This unisex board has a mountain of personality for every riding style. Extra width and a tapered directional shape transform ordinary to extraordinary with maximum agility in any snow scenario. Rock Out Camber with Popster Core and Ghost Basalt Stringers play as a reminder that freestyle can happen anywhere."
        )
    },
    {
        "name": "Huck Knife",
        "brand": "Salomon",
        "gender": "mens",
        "price": "579.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303307_1.png?v=1778699861",

        "styles": ["park"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park"],
        "conditions": ["firm", "groomed", "slush"],
        "feel": ["responsive", "agro"],
        "traits": ["mid", "charger", "butter", "ice", "jumps"],

        "shape": "True-Twin",
        "profile": "Quad Camber",
        "flex": 6,

        "sizes": [
            {
                "length": 149,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 26.2,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.4,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 150,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Our flagship true-twin freestyle board, the Huck Knife, was built for jumps, transition, and rails using our most aggressive camber profile and paired with a versatile flex for precise maneuvers. A steeper nose and tail design provides snap, response, and swing weight reduction while a long list of tech enhances pop and stability at high speeds."
        )
    },
    {
        "name": "Assasin",
        "brand": "Salomon",
        "gender": "mens",
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303301_1.png?v=1778690327",

        "styles": ["all-mountain", "freeride", "park"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["playful", "responsive", "balanced"],
        "traits": ["mid", "stable", "charger", "powder", "rails", "jumps"],

        "shape": "Directional-Twin",
        "profile": "Rock Out Camber",
        "flex": 5,

        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 163,
                "width": "Wide",
                "waistWidth": 26.6,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 165,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 150,
                "maxWeight": 200
            },
        ],

        "notes":  (
            "The Assassin was built fusing our best powder and freestyle shapes to create the ultimate one-board quiver. While staying true to its origin, the Assassin has evolved over the years with a longer nose and tail shape for enhanced performance in deeper snow, while maintaining its superior freestyle abilities in both the park and in the backcountry."
        )
    },
    {
        "name": "Huck Knife Pro",
        "brand": "Salomon",
        "gender": "mens",
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303306_1.png?v=1778699095",

        "styles": ["park"],
        "skill": ["advanced"],

        "terrain": ["groomers", "park"],
        "conditions": ["firm", "groomed"],
        "feel": ["responsive", "agro"],
        "traits": ["stiff", "stable", "charger", "jumps"],

        "shape": "True-Twin",
        "profile": "Quad Camber",
        "flex": 7,

        "sizes": [
            {
                "length": 149,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 26.2,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.4,
                "minWeight": 150,
                "maxWeight": 200
            },
        ],

        "notes": (
            "The Huck Knife Pro is a high-performance freestyle board designed to meet the needs of our most elite park riders. This true twin features our most aggressive camber load with a steeper tip/tail for stability, snap, and response and comes loaded with tech like Damplifier Lite and Ghost Carbon Beams for enhanced park performance and reduced weight."
        )
    },
    {
        "name": "Assasin Pro",
        "brand": "Salomon",
        "gender": "mens",
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303300_1.png?v=1778689126",

        "styles": ["all-mountain", "freeride", "park"],
        "skill": ["advanced"],

        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["responsive", "agro", "balanced"],
        "traits": ["stiff", "stable", "charger", "powder", "jumps"],

        "shape": "Directional-Twin",
        "profile": "Rock Out Camber",
        "flex": 10,

        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 163,
                "width": "Wide",
                "waistWidth": 26.6,
                "minWeight": 150,
                "maxWeight": 200
            },
        ],

        "notes": (
            "Developed with our Pro team for the most demanding riding, the Assassin Pro features our lightest construction and Rock Out Camber for freestyle versatility and effortless float. A long list of tech like Ghost Carbon Beams, Gunslinger Sidewalls, and Popster Core offer a responsive flex and smooth ride for high performance riding in all conditions."
        )
    },

    # Jones (26/27 images)
    {
        "name": "Rally Cat",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "499.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308722_1.png?v=1779469529",

        "styles": ["park", "all-mountain", "freeride"],
        "skill": ["beginner", "intermediate"],

        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "Directional-Twin",
        "profile": "True Medium Camber",
        "flex": 5,

        "sizes": [
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 24.7,
                "minWeight": 110,
                "maxWeight": 160
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 120,
                "maxWeight": 170
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 25.8,
                "minWeight": 130,
                "maxWeight": 180
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 130,
                "maxWeight": 180
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 140,
                "maxWeight": 190
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 161,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 160,
                "maxWeight": 210
            },
            {
                "length": 166,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 170,
                "maxWeight": 220
            },
            {
                "length": 170,
                "width": "Wide",
                "waistWidth": 26.9,
                "minWeight": 170,
                "maxWeight": 220
            },
        ],

        "notes": (
            "When every lap is full of creative potential, the Rally Cat is your key to unlocking it. This playful all-mountain board laces turns and bursts with pop thanks to a mellow camber profile and playful flex from nose to tail. Fast, nimble and addictively fun, the Rally Cat is the perfect resort companion that brings out the best of every rider's style, whatever their level."
        )
    },
    {
        "name": "Frontier 2.0",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308719_1.png?v=1779463769",

        "styles": ["freeride", "all-mountain"],
        "skill": ["beginner", "intermediate"],

        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "Directional",
        "profile": "Freeride CamRock",
        "flex": 5,

        "sizes": [
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 24.6,
                "minWeight": 110,
                "maxWeight": 160
            },
            {
                "length": 153,
                "width": "Regular",
                "waistWidth": 24.9,
                "minWeight": 110,
                "maxWeight": 160
            },
            {
                "length": 155,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 120,
                "maxWeight": 170
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 120,
                "maxWeight": 170
            },
            {
                "length": 158,
                "width": "Wide",
                "waistWidth": 26.5,
                "minWeight": 140,
                "maxWeight": 190
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 140,
                "maxWeight": 190
            },
            {
                "length": 161,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 25.8,
                "minWeight": 160,
                "maxWeight": 210
            },
            {
                "length": 164,
                "width": "Wide",
                "waistWidth": 26.9,
                "minWeight": 170,
                "maxWeight": 220
            },
            {
                "length": 165,
                "width": "Regular",
                "waistWidth": 26.1,
                "minWeight": 170,
                "maxWeight": 220
            },
            {
                "length": 167,
                "width": "Wide",
                "waistWidth": 27.1,
                "minWeight": 170,
                "maxWeight": 220
            },
        ],

        "notes": (
            "Whether you're out in deep winter storms or lapping in the spring sun, the Frontier 2.0 shows up for every day of your season. Intuitive and predictable, it flows between turns, inspires confidence in variable terrain and rewards you with incredible float when the snow’s coming down hard. The Frontier 2.0 makes an ideal daily driver for riders who go out whatever the forecast, but saves its best for deep days."
        )
    },
    {
        "name": "Tweaker 2.0",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308724_1.png?v=1779471136&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "park"],
        "skill": ["intermediate"],

        # Riding Characteristics
        "terrain": ["groomers", "park", "steep"],
        "conditions": ["firm", "groomed", "slush"],
        "feel": ["playful", "balanced"],
        "traits": ["soft", "butter", "rails", "jumps"],

        "shape": "True-Twin",
        "profile": "True Medium Camber",
        "flex": 5,

        # Sizing
        "sizes": [
            {
                "length": 149,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 110,
                "maxWeight": 160
            },
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 25,
                "minWeight": 110,
                "maxWeight": 160
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.2,
                "minWeight": 120,
                "maxWeight": 170
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 130,
                "maxWeight": 180
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": 130,
                "maxWeight": 180
            },
            {
                "length": 159,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 140,
                "maxWeight": 190
            },
            {
                "length": 160,
                "width": "Wide",
                "waistWidth": 26.6,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 160,
                "maxWeight": 210
            },
        ],

        "notes": (
            "Freestyle by design, unrestricted by nature – the Tweaker 2.0 snowboard is the true twin rooted in all-mountain versatility. Its poppy camber and lively flex carve clean lines on groomers and soak up chatter in chopped snow, while keeping the ends playful enough to unlock flatland skills and session every side hit from the summit to lift line. Tap into a new tempo and discover freestyle without boundaries on the Tweaker 2.0."
       )
    },
    {
        "name": "Twin Craft",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308714_1.png?v=1779404561&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        # Riding Characteristics
        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "",
        "profile": "",
        "flex": 6,

        # Sizing
        "sizes": [
            {
                "length": 146,
                "width": "Regular",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
        ],

        "notes": (
       )
    },
    {
        "name": "Mountain Twin",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308721_1.png?v=1779465590&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "park", "freeride"],
        "skill": ["intermediate"],

        # Riding Characteristics
        "terrain": ["groomers", "park", "steep", "off", "everything"],
        "conditions": ["firm", "groomed", "powder", "slush", "everything"],
        "feel": ["responsive", "balanced"],
        "traits": ["mid", "stable", "powder", "jumps", "rails"],

        "shape": "Directional-Twin",
        "profile": "CamRock",
        "flex": 6,

        # Sizing
        "sizes": [
            {
                "length": 149,
                "width": "Regular",
                "waistWidth": 24.4,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 151,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 153,
                "width": "Wide",
                "waistWidth": 25.7,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 156,
                "width": "Wide",
                "waistWidth": 25.9,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 157,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 158,
                "width": "Ultra Wide",
                "waistWidth": 27.8,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.1,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 161,
                "width": "Ultra Wide",
                "waistWidth": 28,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 162,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 163,
                "width": "Regular",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 164,
                "width": "Ultra Wide",
                "waistWidth": 28.2,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 165,
                "width": "Wide",
                "waistWidth": 26.7,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 168,
                "width": "Wide",
                "waistWidth": 26.9,
                "minWeight": ,
                "maxWeight": 
            },
        ],

        "notes": (
            "The Mountain Twin has been a fixture in our line since day one and remains our bestselling snowboard in the line. Designed for riders who roam the whole resort, the Mountain Twin's medium flex and versatile CamRock profile slashes, jumps and carves every run, then keeps you afloat when the snow starts falling. Hone your skills, discover new lines and build your bag of tricks on our definitive do-it-all snowboard."
       )
    },
    {
        "name": "Mind Expander 2.0",
        "brand": "Regular",
        "gender": ["mens"],
        "price": "629.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308713_1.png?v=1779403675&width=800&height=800&crop=center",

        # Riding Style
        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        # Riding Characteristics
        "terrain": ["groomers", "steep", "off"],
        "conditions": ["firm", "groomed", "powder", "slush"],
        "feel": ["playful", "balanced"],
        "traits": ["mid", "stable", "powder", "jumps"],

        "shape": "Directional",
        "profile": "Float CamRocker",
        "flex": 7,

        # Sizing
        "sizes": [
            {
                "length": 142,
                "width": "Regular",
                "waistWidth": 24.8,
                "minWeight": 110,
                "maxWeight": 160
            },
            {
                "length": 146,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 120,
                "maxWeight": 170
            },
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 25.4,
                "minWeight": 130,
                "maxWeight": 180
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 25.7,
                "minWeight": 150,
                "maxWeight": 200
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 26,
                "minWeight": 170,
                "maxWeight": 220 ("plus")
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 26.8,
                "minWeight": 170,
                "maxWeight": 220 ("plus")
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
            "Reimagine the mountain with the Mind Expander 2.0. The alternative all-mountain board, shaped by Chris Christenson, lets creative riders draw lines that blend freeride, freestyle and surf styles in all snow conditions. Redesigned with a new shape and profile, the board brings more versatility into the resort, without limiting what made it legendary in powder. Expand your mind – and your mountain – with the Mind Expander 2.0."
       )
    },
    {
        "name": "Hovercraft 2.0",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100291901.Hovercraft2.0.1.png?v=1766013699",
        

        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "terrain": ["groomers", "off"],
        "conditions": ["firm", "groomed", "powder"],
        "feel": ["responsive", "agro"],
        "traits": ["stiff", "stable", "carving", "powder"],

        "shape": "Volume-Shifted Directional",
        "profile": "Float CamRock",
        "flex": 6,

        "sizes": [
            {
                "length": 144,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": 90,
                "maxWeight": 140
            },
            {
                "length": 148,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": 90,
                "maxWeight": 140
            },
            {
                "length": 152,
                "width": "Regular",
                "waistWidth": 25.9,
                "minWeight": 110,
                "maxWeight": 160
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 26.3,
                "minWeight": 130,
                "maxWeight": 180
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 26.7,
                "minWeight": 160,
                "maxWeight": 210
            },
            {
                "length": 164,
                "width": "Regular",
                "waistWidth": 27.1,
                "minWeight": 170,
                "maxWeight": 220 ("plus")
            },
        ],

        "notes": (
            "An institution in the Jones line and a purpose-built powder craft, the Hovercraft 2.0 is built for unforgettable turns thanks to a volume-shifted design that enhances float and maneuverability in deep conditions. Weave lines in the trees, surf wide-open bowls and carve groomers on your way to the secret stash, the Hovercraft 2.0 reveals new lines on every mountain. Now evolved with Re-Up Tech stringers upcycled from old snowboards."
       )
    },
    {
        "name": "Aviator 2.0",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100291892.Aviator2.1.png?v=1765994099&width=800&height=800&crop=center",

        "styles": ["all-mountain", "freeride", "park"],
        "skill": ["intermediate", "advanced"],

        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "Directional Twin",
        "profile": "True High Camber",
        "flex": 8,

        # Sizing
        "sizes": [
            {
                "length": 147,
                "width": "Regular",
                "waistWidth": 24.2,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 150,
                "width": "Regular",
                "waistWidth": 24.5,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 153,
                "width": "Wide",
                "waistWidth": 25.9,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 154,
                "width": "Regular",
                "waistWidth": 24.9,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 156,
                "width": "Regular",
                "waistWidth": 25.1,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 157,
                "width": "Wide",
                "waistWidth": 26.1,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 158,
                "width": "Regular",
                "waistWidth": 25.3,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 159,
                "width": "Wide",
                "waistWidth": 26.3,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 160,
                "width": "Regular",
                "waistWidth": 25.5,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 162,
                "width": "Regular",
                "waistWidth": 25.6,
                "minWeight": ,
                "maxWeight": 
            },
            {
                "length": 163,
                "width": "Wide",
                "waistWidth": 26.6,
                "minWeight": ,
                "maxWeight": 
            },
        ],

        "notes": (
            "The Aviator 2.0 is a performance all-mountain board for banking turns, getting airborne and pitching into the fall line with full commitment. This precision-focused directional twin features a full camber profile and responsive, lightweight core to inspire Mach speed descents and g-force turns with steely composure. Lock onto every line, clear for take off and landing, and push your riding to new heights with the Aviator 2.0."
       )
    },
    {
        "name": "Tweaker Pro 2.0",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308723_1.png?v=1779472559&width=800&height=800&crop=center",

        "styles": [""],
        "skill": [""],

        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "",
        "profile": "",
        "flex": ,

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
    },
    {
        "name": "Stratos",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100291897.Stratos.1.png?v=1766000848",

        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 6,

        "notes": (
            ""
        )
    },
    {
        "name": "Free Carver 6000",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308715_1.png?v=1779405784",

        "styles": ["carving"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 6,

        "notes": (
            ""
        )
    },
    {
        "name": "Free Carver 9000",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308733_1.png?v=1779406817",

        "styles": ["carving"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,

        "notes": (
            ""
        )
    },
    {
        "name": "Howler",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308718_1.png?v=1779462047",

        "styles": ["freeride", "park"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,

        "notes": (
            ""
        )
    },
    {
        "name": "Storm Wolf",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308712_1.png?v=1779401974",

        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,

        "notes": (
            ""
        )
    },
    {
        "name": "Mountain Twin Pro",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "729.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308720_1.png?v=1779466234",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional-twin",
        "profile": "",
        "flex": 8,

        "notes": (
            ""
        )
    },
    {
        "name": "Storm Chaser",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "729.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308711_1.png?v=1779399040",

        "styles": ["freeride"],
        "skill": ["advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 6,

        "notes": (
            ""
        )
    },
    {
        "name": "Flagship",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "749.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308717_1.png?v=1779458790",

        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,


        "notes": (
            ""
        )
    },
    {
        "name": "Flagship pro",
        "brand": "Jones",
        "gender": ["mens"],
        "price": "949.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308716_1.png?v=1779460684",

        "styles": ["freeride"],
        "skill": ["advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 10,


        "notes": (
            ""
        )
    },

    # WOMENS JONES OPTIONS
    {
        "name": "Howler",
        "brand": "Jones",
        "gender": ["womens"],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308726_1.png?v=1779488948",

        "styles": ["freeride", "park"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,

        "notes": (
            ""
        )
    },
    {
        "name": "Rally Cat",
        "brand": "Jones",
        "gender": ["womens"],
        "price": "499.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308730_1.png?v=1779747357",

        "styles": ["freeride"],
        "skill": ["beginner", "intermediate", "advanced"],

        "shape": "directional-twin",
        "profile": "",
        "flex": 4,

        "notes": (
            ""
        )
    },
    {
        "gender": ["womens"],
        "name": "Twin Sister",
        "brand": "Jones",
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308729_1.png?v=1779748198",

        "styles": ["freeride", "all-mountain", "park"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional-twin",
        "profile": "",
        "flex": 6,

        "notes": (
            ""
        )
    },
    {
        "name": "Stratos",
        "brand": "Jones",
        "gender": ["womens"],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308726_1.png?v=1779488948",

        "styles": ["freeride", "carving"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 7,
        

        "notes": (
            ""
        )
    },
    {
        "name": "Dream Weaver 2.0",
        "brand": "Jones",
        "gender": ["womens"],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308727_1.png?v=1779489749",

        "styles": ["freeride"],
        "skill": ["beginner", "intermediate"],

        "shape": "directional",
        "profile": "",
        "flex": 4,
        

        "notes": (
            ""
        )
    },
    {
        "name": "Airheart 2.0",
        "brand": "Jones",
        "gender": ["womens"],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100291911.WsAirheart2.1.png?v=1765996662",

        "styles": ["all-mountain", "park"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,

        "notes": (
            ""
        )
    },
    {
        "name": "Flagship",
        "brand": "Jones",
        "gender": ["womens"],
        "price": "749.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100308725_1.png?v=1779487050",

        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,
        
        "notes": (
            ""
        )
    },
    
    # Burton
    {
        "name": "Family Tree Hometown Hero Earth",
        "brand": "Burton",
        "gender": ["mens", "womens"],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304029_ERTH_1.png?v=1781281322",

        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 6,

 
        "notes": (
            ""
        )
    },
    {
        "name": "Process Good Dog",
        "brand": "Burton",
        "gender": ["mens", "womens"],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304034_GDDG_1.png?v=1781291799",

        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate"],

        "shape": "true-twin",
        "profile": "",
        "flex": 3,

        "notes": (
            ""
        )
    },
    {
        "name": "Good Company Alien",
        "brand": "Burton",
        "gender": ["mens"],
        "price": "449.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304031_ALN_1.png?v=1781286322",

        "styles": ["park"],
        "skill": ["Intermediate", "advanceed"],

        "shape": "true-twin",
        "profile": "",
        "flex": 4,
        

        "notes": (
            ""
        )
    },
    {
        "name": "Custom Camber Faded",
        "brand": "Burton",
        "gender": ["mens"],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100286226_FDD_1.png?v=1781201022",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 7,
        

        "notes": (
            ""
        )
    },
    {
        "name": "Custom X",
        "brand": "Burton",
        "gender": ["mens"],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304033_ETCH_1.png?v=1781288203",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 8,
        
        "notes": (
            ""
        )
    },
    {
        "name": "Spellbinder",
        "brand": "Burton",
        "gender": ["mens", "womens"],
        "price": "449.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304030_SPNT_1.png?v=1781282768",

        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate"],

        "shape": "directional",
        "profile": "",
        "flex": 3,
    
        "notes": (
            ""
        )
    },
    {
        "name": "Cultivator",
        "brand": "Burton",
        "gender": ["mens"],
        "price": "399.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304032_DMST_1.png?v=1781279864",

        "styles": ["all-mountain", "park"],
        "skill": ["beginner"],

        "shape": "true-twin",
        "profile": "",
        "flex": 2,

        "notes": (
            ""
        )
    },
    {
        "name": "Process Bad Dog",
        "brand": "Burton",
        "gender": ["mens"],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304034_BDDG_1.png?v=1781291847",

        "styles": ["all-mountain", "park"],
        "skill": ["intermediate", "advanced"],

        "shape": "true-twin",
        "profile": "",
        "flex": 4,

        "notes": (
            ""
        )
    },
    # Read this one in store
    {
        "name": "Womens Yeasayer Camber",
        "brand": "Burton",
        "gender": ["womens"],
        "price": "529.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304036_PAWS_1.png?v=1781566581",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "true-twin",
        "profile": "",
        "flex": 4,
        

        "notes": (
            ""
        )
    },
    {
        "name": "Womens Feelgood",
        "brand": "Burton",
        "gender": ["womens"],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100304035_TTRP_1.png?v=1781565321",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 6,

        "notes": (
            ""
        )
    },
    {
        "name": "Womens Feelgood Flying V",
        "brand": "Burton",
        "gender": ["womens"],
        "price": "649.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100286228_FTRK_1.png?v=1750432453",

        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "profile": "",
        "flex": 5,
        
        "notes": (
            ""
        )
    },
    {
        "name": "Cultivator",
        "brand": "Burton",
        "gender": ["womens"],
        "price": "399.95",
        "image": "https://www.burton.com/cdn/shop/files/311741148Q_1.webp?v=1783957378&width=620",

        "styles": ["all-mountain", "park"],
        "skill": ["beginner"],

        "shape": "true-twin",
        "profile": "",
        "flex": 2,

        "notes": (
            ""
        )
    }
]