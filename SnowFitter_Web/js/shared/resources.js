function directoryLink(icon, title, description, url) {

    return `
        <a class="directory-card directory-link"
           href="${url}"
           target="_blank"
           rel="noopener noreferrer">

            <div class="card-icon">${icon}</div>

            <div class="card-content">
                <h3>${title}</h3>
                <p>${description}</p>
            </div>

            <span class="card-arrow">↗</span>

        </a>
    `;
}


// =============================
// MOUNTAIN WEBCAMS
// =============================

function webcamsHTML() {

    return `
        <main class="home-container page">

            <section class="home-hero">

                <p class="home-eyebrow">
                    MOUNTAIN CONDITIONS
                </p>

                <h1>WEBCAMS</h1>

                <p class="home-subtitle">
                    Explore mountain conditions before
                    heading to the resort.
                </p>

            </section>

            <div class="directory-grid">

                ${directoryLink(
                    '🏔️',
                    'Mammoth Mountain',
                    'Resort webcams and mountain conditions.',
                    'https://www.mammothmountain.com/'
                )}

                ${directoryLink(
                    '🏔️',
                    'June Mountain',
                    'Explore June Mountain conditions.',
                    'https://www.junemountain.com/'
                )}

                ${directoryLink(
                    '🏔️',
                    'Big Bear Mountain Resort',
                    'Bear Mountain, Snow Summit and Snow Valley.',
                    'https://www.bigbearmountainresort.com/'
                )}

                ${directoryLink(
                    '🏔️',
                    'Mountain High',
                    'Southern California mountain conditions.',
                    'https://www.mthigh.com/'
                )}

                ${directoryLink(
                    '🏔️',
                    'Palisades Tahoe',
                    'Explore Lake Tahoe mountain conditions.',
                    'https://www.palisadestahoe.com/'
                )}

            </div>

        </main>
    `;
}


// =============================
// EXTERNAL RESOURCES
// =============================

function resourcesHTML() {

    return `
        <main class="home-container page">

            <section class="home-hero">

                <p class="home-eyebrow">
                    EXPLORE THE INDUSTRY
                </p>

                <h1>RESOURCES</h1>

                <p class="home-subtitle">
                    Gear reviews, magazines, news
                    and mountain culture.
                </p>

            </section>

            <div class="directory-grid">

                ${directoryLink(
                    '🏂',
                    'Snowboard Magazine',
                    'Snowboarding culture, gear and stories.',
                    'https://snowboardmag.com/'
                )}

                ${directoryLink(
                    '🏂',
                    'Whitelines',
                    'Snowboard reviews, equipment and news.',
                    'https://whitelines.com/'
                )}

                ${directoryLink(
                    '🎿',
                    'FREESKIER',
                    'Skiing culture, equipment and industry news.',
                    'https://freeskier.com/'
                )}

                ${directoryLink(
                    '📖',
                    'Blister Review',
                    'Detailed ski and snowboard gear reviews.',
                    'https://blisterreview.com/'
                )}

                ${directoryLink(
                    '🏂',
                    'Snowboarding Profiles',
                    'Snowboard equipment reviews and comparisons.',
                    'https://snowboardingprofiles.com/'
                )}

                ${directoryLink(
                    '🎿',
                    'Powder',
                    'Skiing stories, equipment and mountain culture.',
                    'https://www.powder.com/'
                )}

            </div>

        </main>
    `;
}


// =============================
// ROAD CONDITIONS
// =============================

function roadsHTML() {

    return `
        <main class="home-container page">

            <section class="home-hero">

                <p class="home-eyebrow">
                    PLAN YOUR DRIVE
                </p>

                <h1>ROAD CONDITIONS</h1>

                <p class="home-subtitle">
                    Check official road conditions before
                    traveling to the mountains.
                </p>

            </section>

            <div class="directory-grid">

                ${directoryLink(
                    '🗺️',
                    'Caltrans QuickMap',
                    'Traffic, chain controls, cameras and closures.',
                    'https://quickmap.dot.ca.gov/'
                )}

                ${directoryLink(
                    '🚗',
                    'California Highway Conditions',
                    'Check current conditions by highway number.',
                    'https://roads.dot.ca.gov/'
                )}

                ${directoryLink(
                    '⚠️',
                    'CHP Traffic Incidents',
                    'California Highway Patrol traffic reports.',
                    'https://cad.chp.ca.gov/'
                )}

                ${directoryLink(
                    '❄️',
                    'Caltrans Winter Driving',
                    'Chain requirements and winter driving safety.',
                    'https://dot.ca.gov/travel/winter-driving-tips'
                )}

            </div>

            <div class="warning-box">

                Always verify current chain requirements
                and road closures through official sources
                before traveling.

            </div>

        </main>
    `;
}