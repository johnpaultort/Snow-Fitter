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

    const quickMapURL = 
        'https://quickmap.dot.ca.gov/?view=33.7250%2C-117.9529%2C10&layers=full_closures%2Clane_closures%2Cspeed';
        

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

            <!-- Cal Trans QUICKMAP -->

            <section class="quickmap-section">
                <div class="quickmap-header">

                    <div class="quickmap-icon">🗺️</div>
                    <div>
                        <h2>CALTRANS QUICKMAP</h2>

                        <p>
                            Official California traffic
                            and highway information.
                        </p>
                    </div>
                </div>

                <div class="quickmap-live">

                    <iframe 
                        src="${quickMapURL}"
                        title="Caltrans Live QuickMap"
                        loading="eager"
                        allowfullscreen>
                    </iframe>
                </div>

                <div class="quickmap-features">

                    <div>❄️ Chain Controls</div>

                    <div>🚗 Traffic Speeds</div>

                    <div>🚧 Road Closures</div>

                    <div>📹 Highway Cameras</div>

                    <div>⚠️ CHP Incidents</div>

                    <div>🚜 Snow Plows</div>
                </div>

                <a class="quickmap-button"
                   href="${quickMapURL}"
                   target="_blank"
                   rel="noopener noreferrer">

                    OPEN LIVE QUICKMAP ↗

                </a>

                <p class="quickmap-note">
                    Enable the Chain Controls layer on
                    QuickMap to view current chain restrictions.
                    Live information is provided by Caltrans.
                </p>

            </section>

            <!-- ADDITIONAL ROAD RESOURCES -->

            <section class="road-resources">

                <div class="directory-heading">

                    <h2>ADDITIONAL ROAD RESOURCES</h2>

                    <p>
                        Official resources for safe mountain travel.
                    </p>

                </div>

                <div class="directory-grid">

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

            </section>

            <div class="warning-box">

                Always verify current chain requirements,
                weather conditions and road closures
                through official sources before traveling.

            </div>

            <footer class="home-footer">

                SNOW FITTER · BUILT FOR THE MOUNTAINS

            </footer>

        </main>
    `;
}
