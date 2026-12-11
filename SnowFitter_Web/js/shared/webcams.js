
const WEBCAM_RESORTS = [
    {
        id: 'mammoth',
        name: 'Mammoth Mountain',
        logo: 'images/resorts/mammoth.png',
        website: 'https://www.mammothmountain.com/on-the-mountain/mammoth-webcam',
        cameras: []
    },
    {
        id: 'june',
        name: 'June Mountain',
        logo: 'images/resorts/june.png',
        website: 'https://www.junemountain.com/mountain-information/live-cams',
        cameras: [
            {
                id: 'main-lodge',
                name: 'Main Lodge',
                elevation: "8,909 ft",
                image: 'images/webcams/mammoth/main-lodge.jpg',
                url: 'https://www.youtube-nocookie.com/embed/m4u2kGpkYD4?autoplay=1&mute=1&playsinline=1'
            }
        ]
    },
    {
        id: 'bigbear',
        name: 'Big Bear Mountain Resort',
        logo: 'images/resorts/bigbear.png',
        website: 'https://www.bigbearmountainresort.com/webcams',
        cameras: [
            {
                name: 'Snow Summit - Miracle Mile',
                url: 'https://www.youtube-nocookie.com/embed/1sa8cuSm7dk'
            }
        ]
    },
    {
        id: 'mountainhigh',
        name: 'Mountain High',
        logo: 'images/resorts/mountainhigh.png',
        website: 'https://www.mthigh.com/',
        cameras: []
    },
    {
        id: 'palisades',
        name: 'Palisades Tahoe',
        logo: 'images/resorts/palisades.png',
        website: 'https://www.palisadestahoe.com/mountain-information/webcams',
        cameras: []
    }
];


// =============================
// WEBCAM HOMEPAGE
// =============================

function webcamsHTML() {

    return `
        <main class="home-container page">

            <section class="home-hero">

                <p class="home-eyebrow">
                    MOUNTAIN CONDITIONS
                </p>

                <h1>MOUNTAIN WEBCAMS</h1>

                <p class="home-subtitle">
                    Explore live mountain conditions
                    from your favorite resorts.
                </p>

            </section>

            <div class="resort-grid">

                ${WEBCAM_RESORTS.map(resort => `
                    <button
                        class="resort-card"
                        onclick="showResortCameras('${resort.id}')">

                        <img
                            class="resort-logo"
                            src="${resort.logo}"
                            alt="${resort.name} logo"
                            onerror="this.hidden = true"
                        >

                        <h3>${resort.name}</h3>

                        <span>VIEW WEBCAMS →</span>

                    </button>
                `).join('')}

            </div>

            <section id="webcam-display">

                <p class="webcam-placeholder">
                    Select a mountain to view its webcams.
                </p>

            </section>

            <footer class="home-footer">
                SNOW FITTER · BUILT FOR THE MOUNTAINS
            </footer>

        </main>
    `;
}


// =============================
// DISPLAY RESORT CAMERAS
// =============================

function showResortCameras(resortId) {

    const resort = WEBCAM_RESORTS.find(
        item => item.id === resortId
    );

    const display = document.getElementById(
        'webcam-display'
    );

    if (!resort || !display) return;

    display.innerHTML = `
        <div class="webcam-heading">

            <h2>${resort.name}</h2>

            <p>Select a camera to watch live.</p>

        </div>

        <div class="webcam-grid">

            ${resort.cameras.map(camera => `
                <article class="webcam-card">

                    <div class="webcam-card-header">

                        <h3>${camera.name}</h3>

                        <span>${camera.elevation || ''}</span>

                    </div>

                    <div class="webcam-player"
                         id="camera-${index}">

                        <button
                            class="webcam-preview"
                            onclick="playWebcam('${resort.id}', ${index})">
                            
                            <img
                                src="${camera.image}"
                                alt="${camera.name}"
                                loading="lazy"
                                decoding="async"
                                onerror="this.hidden = true"
                            >

                            <span class="webcam-play-icon">
                                ▶
                            </span>

                            <span class="webcam-play-label">
                                WATCH LIVEE!
                            </span>
                        </button>
                    </div>

                    <button
                        class="webcam-stop"
                        onclick="stopWebcam('${resort.id}', ${index})">

                        Stop Camera
                    </button>

                </article>
            `).join('')}

        </div>

        ${resort.cameras.length === 0 ? `
            <div class="info-box">
                Embedded cameras for this resort
                are not configured yet.
            </div>
        ` : ''}

        <a class="webcam-source"
            href="${resort.website}"
            target="_blank"
            rel="noopener noreferrer">

            Official webcam source ↗

        </a>
    `;

    display.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });
}


let activeWebcam = null;


// =============================
// PLAY LIVE WEBCAM
// =============================

function playWebcam(resortId, cameraIndex) {

    const resort = WEBCAM_RESORTS.find(
        item => item.id === resortId
    );

    const camera = resort?.cameras[cameraIndex];

    if (!camera) return;

    // Stop the previous camera.

    if (activeWebcam) {

        stopWebcam(
            activeWebcam.resortId,
            activeWebcam.cameraIndex
        );

    }

    const player = document.getElementById(
        `camera-${cameraIndex}`
    );

    if (!player) return;

    player.innerHTML = `
        <iframe
            src="${camera.url}"
            title="${camera.name} webcam"
            allow="autoplay; encrypted-media; fullscreen; picture-in-picture"
            allowfullscreen>
        </iframe>
    `;

    activeWebcam = {
        resortId,
        cameraIndex
    };
}


// =============================
// STOP LIVE WEBCAM
// =============================

function stopWebcam(resortId, cameraIndex) {

    const resort = WEBCAM_RESORTS.find(
        item => item.id === resortId
    );

    const camera = resort?.cameras[cameraIndex];

    const player = document.getElementById(
        `camera-${cameraIndex}`
    );

    if (!camera || !player) {
        activeWebcam = null;
        return;
    }

    player.innerHTML = `
        <button
            class="webcam-preview"
            onclick="playWebcam('${resortId}', ${cameraIndex})">

            <img
                src="${camera.image}"
                alt="${camera.name}"
                loading="lazy"
                onerror="this.hidden = true"
            >

            <span class="webcam-play-icon">
                ▶
            </span>

            <span class="webcam-play-label">
                WATCH LIVE
            </span>

        </button>
    `;

    activeWebcam = null;
}

