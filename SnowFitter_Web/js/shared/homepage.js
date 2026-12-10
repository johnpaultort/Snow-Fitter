function homepageHTML() {

    return `
        <main class="home-container page">

            <section class="home-hero">

                <p class="home-eyebrow">
                    YOUR MOUNTAIN COMPANION
                </p>

                <h1>SNOW FITTER</h1>

                <p class="home-subtitle">
                    Everything you need before heading
                    to the mountain.
                </p>

            </section>

            <section class="home-directory">

                <div class="directory-heading">

                    <h2>Explore</h2>

                    <p>
                        Choose where your next adventure begins.
                    </p>

                </div>

                <div class="directory-grid">

                    <!-- WEBCAMS -->

                    <button class="directory-card"
                            onclick="navigate('webcams')">

                        <div class="card-icon">📹</div>

                        <div class="card-content">

                            <h3>Mountain Webcams</h3>

                            <p>
                                Explore live mountain views
                                and resort conditions.
                            </p>

                        </div>

                        <span class="card-arrow">→</span>

                    </button>

                    <!-- RESOURCES -->

                    <button class="directory-card"
                            onclick="navigate('resources')">

                        <div class="card-icon">📖</div>

                        <div class="card-content">

                            <h3>Resources</h3>

                            <p>
                                Discover magazines, gear reviews,
                                industry news and snow culture.
                            </p>

                        </div>

                        <span class="card-arrow">→</span>

                    </button>

                    <!-- ROAD CONDITIONS -->

                    <button class="directory-card"
                            onclick="navigate('roads')">

                        <div class="card-icon">🚗</div>

                        <div class="card-content">

                            <h3>Road Conditions</h3>

                            <p>
                                Check chain controls, traffic,
                                closures and highway conditions.
                            </p>

                        </div>

                        <span class="card-arrow">→</span>

                    </button>

                    <!-- PERFECT FIT -->

                    <button class="directory-card"
                            onclick="navigate('landing')">

                        <div class="card-icon">🎿</div>

                        <div class="card-content">

                            <h3>Find Your Perfect Fit</h3>

                            <p>
                                Discover skis, snowboards,
                                boots, bindings and accessories.
                            </p>

                        </div>

                        <span class="card-arrow">→</span>

                    </button>

                </div>

            </section>

            <footer class="home-footer">

                SNOW FITTER · BUILT FOR THE MOUNTAINS

            </footer>

        </main>
    `;
}