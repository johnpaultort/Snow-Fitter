import json

SNOWBOARDS = [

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

        "shape": "directional-twin",
        "profile": "camber",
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
        "gender": ["mens"],
        "name": "Evil Twin",
        "brand": "Bataleon",
        "price": "589.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100309164_1.png?v=1780606727",
                
        "styles": ["park"],
        "skill": ["beginner", "intermediate", "advanced"],

        "terrain": ["groomers", "park"],
        "conditions": ["everything"],
        "feel": ["playful", "balanced"],
        "traits": ["butters", "rails", "jumps"],

        "shape": "true-twin",
        "profile": "camber",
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
    
# Bataleon
    # Women Bataleon
    {
        "gender": "womens",
        "name": "Push Up",
        "brand": "Bataleon",
        "price": "539.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100309165_1.png?v=1780611235",

        "styles": ["all-mountain", "park", "freeride"],
        "skill": ["beginner", "intermediate", "advanced"],

        "terrain": ["everything"],
        "conditions": ["everything"],
        "feel": ["playful", "responsive", "agro", "balanced"],
        "traits": ["mid", "butters", "jumps", "rails"],

        "shape": "directional-twin",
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
    {
        "gender": "womens",
        "name": "Feelbetter",
        "brand": "Bataleon",
        "price": "489.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100309166_1.png?v=1780612053",

        "styles": ["park"],
        "skill": ["beginner", "intermediate"],

        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "directional-twin",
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

    # Capita
        # Mens
    {
        "gender": "mens",
        "name": "Resort Twin",
        "brand": "Capita",
        "styles": ["park", "resort"],
        "skill": ["intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5,
        "lengths": [152, 154, 156, 158, 160],
        "wide_lengths": [155, 158],
        "price": "599.95",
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
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
        ],
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Mercury",
        "brand": "Capita",
        "styles": ["all-mountain", "freeride"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "directional",
        "flex": 6.5,
        "lengths": [147, 150, 153, 155, 157, 159, 161],
        "wide_lengths": [156, 158, 160, 162],
        "price": "699.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303367-ONE-1.png?v=1778714939",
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
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
        ],
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Mega Merc",
        "brand": "Capita",
        "price": "999.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303357-ONE-1.png?v=1778537175",


        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],

        "shape": "directional",
        "flex": 7,
                
        "terrain": [""],
        "conditions": [""],
        "feel": [""],
        "traits": [""],

        "shape": "directional",
        "profile": "",
        "flex": 7,
        
        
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
            {
                "length": ,
                "width": "",
                "waistWidth": ,
                "minWeight": ,
                "maxWeight": 
            },
        ],
        
        "notes": "Capitas staple in my opinion, cannot go wrong with this board as it does everything great."
    },
    {
        # Identity
        "name": "Mega Death",
        "brand": "Capita",
        "gender": ["mens"],
        "price": "1,199.95",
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
        "gender": "mens",
        "name": "Mega Death",
        "brand": "Capita",
        "styles": ["all-mountain", "freeride"],
        "skill": ["advanced"],
        "shape": "directional",
        "flex": 6.5,
        "lengths": [156, 159, 162],
        "wide_lengths": [157, 161, 165, 169],
        "price": "1,199.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303355-ONE-2.png?v=1778531228",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Kazu Kokubo Pro",
        "brand": "Capita",
        "styles": ["freeride", "all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 6.5,
        "lengths": [151, 154, 157, 160],
        "wide_lengths": [155, 158, 161, 164],
        "price": "679.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303369-ONE-1.png?v=1779749673",
        "image_wide": "https://www.sportsbasement.com/cdn/shop/files/100303359-ONE-1.png?v=1778597250",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "D.O.A.",
        "brand": "Capita",
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5.5,
        "lengths": [148, 150, 152, 154, 156, 158, 160, 162, 164],
        "wide_lengths": [153, 155, 157, 159, 161],
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303361-ONE-1.png?v=1778605725",
        "image_wide": "https://www.sportsbasement.com/cdn/shop/files/100303377-ONE-1.png?v=1778607418",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Super D.O.A.",
        "brand": "Capita",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5.5,
        "lengths": [152, 154, 156, 158, 160],
        "wide_lengths": [155, 157, 159, 161, 163],
        "price": "599.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303359-ONE-1.png?v=1778597250",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Sidewinder",
        "brand": "Capita",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5.5,
        "lengths": [148, 150, 152, 154, 156, 158, 160],
        "price": "549.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303362-ONE-2.png?v=1778612047",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Black Snowboard of Death",
        "brand": "Capita",
        "styles": ["all-mountain", "freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 6.5,
        "lengths": [156, 159, 162],
        "wide_lengths": [157, 161, 165],
        "price": "749.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303363-ONE-1.png?v=1778616675",
        "notes": ""
    },
    {
        "gender": "mens",
        "name": "Matriarch",
        "brand": "Capita",
        "styles": ["all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "true-twin",
        "flex": 5.5,
        "lengths": [155, 158, 161],
        "wide_lengths": [157, 160],
        "price": "729.95",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100303365-ONE-1.png?v=1778648036",
        "notes": ""
    },

    # United Shapes (25/26 images)
    {
        "gender": "mens",
        "name": "Horizon",
        "brand": "United Shapes",
        "styles": ["all-mountain"],
        "skill": ["beginner", "intermediate", "advanced"],
        "shape": "directional-twin",
        "flex": 5,
        "lengths": [143, 147, 151, 155, 159],
        "price": "649",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100295818_1.png?v=1766423862",
        "notes": "For those who like simple. Any board from the United Shapes line comes with matte top sheet. This board is for those who want to do everything, this board has no limits. "
                 "Not to mention the tortional flex this board has allows for quick response."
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
        "gender": "mens",
        "name": "Deep Reach",
        "brand": "United Shapes",
        "styles": ["freeride"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [144, 148, 152, 156, 160],
        "price": "749.00",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100311644-ONE-1.png?v=1784907685",
        "notes": "The Deep Reach is amazing at holding edges, and carving really fun on those powder days."
    },
    {
        "gender": "mens",
        "name": "Cadet",
        "brand": "United Shapes",
        "styles": ["freeride", "carving", "all-mountain"],
        "skill": ["intermediate", "advanced"],
        "shape": "directional",
        "flex": 8,
        "lengths": [144, 148, 152, 156, 160],
        "price": "599",
        "image": "https://www.sportsbasement.com/cdn/shop/files/100295816_1.png?v=1766425330",
        "notes": "This board is so amazing at everything, looking for something that does everything this is the one (We had a customer heli ride in this). The stiffness on this board "
                 "allows it to be stable at high speeds, the edge control is instant this board wants to move."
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