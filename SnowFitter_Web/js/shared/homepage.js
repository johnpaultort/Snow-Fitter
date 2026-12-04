
function renderHomePage() {
    const app = document.getElementById("app");

    app.innerHTML = `
        <main class="home-container">

            <section class="home-hero">
                <p class="home-eyebrow">YOUR MOUNTAIN COMPANION</p>

                <h1>SNOW FITTER</h1>

                <p class="home-subtitle">
                    Everything you need before heading to the mountain.
                </p>
            </section>

            <section class="home-directory">

                <div class="directory-heading">
                    <h2>Explore</h2>
                    <p>Choose where you want to go.</p>
                </div>

                <div class="directory-grid">

                    <div class="directory-card"
                         onclick="openDirectory('gear')">

                        <div class="card-icon">⛷</div>

                        <div class="card-content">
                            <h3>Find Your Fit</h3>
                            <p>
                                Discover skis, snowboards
                                and the right equipment.
                            </p>
                        </div>

                        <span class="card-arrow">→</span>
                    </div>

                    <div class="directory-card"
                         onclick="openDirectory('roads')">

                        <div class="card-icon">🚗</div>

                        <div class="card-content">
                            <h3>Road Conditions</h3>
                            <p>
                                Check chain controls,
                                closures and highway conditions.
                            </p>
                        </div>

                        <span class="card-arrow">→</span>
                    </div>

                    <div class="directory-card"
                         onclick="openDirectory('webcams')">

                        <div class="card-icon">📹</div>

                        <div class="card-content">
                            <h3>Mountain Webcams</h3>
                            <p>
                                See live mountain views
                                from your favorite resorts.
                            </p>
                        </div>

                        <span class="card-arrow">→</span>
                    </div>

                    <div class="directory-card"
                         onclick="openDirectory('snow')">

                        <div class="card-icon">❄</div>

                        <div class="card-content">
                            <h3>Snow Reports</h3>
                            <p>
                                Explore snowfall,
                                weather and mountain conditions.
                            </p>
                        </div>

                        <span class="card-arrow">→</span>
                    </div>

                </div>
            </section>

            <footer class="home-footer">
                SNOW FITTER · BUILT FOR THE MOUNTAINS
            </footer>

        </main>
    `;
}

function openDirectory(section) {

    switch (section) {

        case "gear":
            // Connect this to your existing gear selection screen.
            if (typeof renderStart === "function") {
                renderStart();
            } else {
                console.warn("Gear selection function not connected yet.");
            }
            break;

        case "roads":
            console.log("Road Conditions page coming soon.");
            break;

        case "webcams":
            console.log("Mountain Webcams page coming soon.");
            break;

        case "snow":
            console.log("Snow Reports page coming soon.");
            break;
    }
}