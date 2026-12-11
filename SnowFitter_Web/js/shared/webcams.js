
// =============================
// WEBCAM CONFIGURATION
// =============================

function youtubeCamera(id, name, videoId, elevation = '', image = '') {
    return {
        id,
        name,
        elevation,
        image,
        thumbnail: `https://i.ytimg.com/vi/${videoId}/hqdefault.jpg`,
        url: `https://www.youtube-nocookie.com/embed/${videoId}?autoplay=1&mute=1&playsinline=1`
    };
}

const WEBCAM_RESORTS = [
    {
        id: 'mammoth',
        name: 'Mammoth Mountain',
        logo: 'js/images/resort/mammoth.webp',
        website: 'https://www.mammothmountain.com/on-the-mountain/mammoth-webcam',

        cameras: [
            youtubeCamera(
                'main-lodge',
                'Main Lodge',
                'm4u2kGpkYD4',
                '8,909 ft',
                'images/webcams/mammoth/main-lodge.jpg'
            ),
            youtubeCamera(
                'summit',
                'The Summit',
                'awxz_oIlJE0',
                '11,053 ft'
            ),
            youtubeCamera(
                'mccoy',
                'McCoy Station',
                'jFK8bVYad0M',
                '9,630 ft'
            ),
            youtubeCamera(
                'canyon',
                'Canyon Lodge',
                '9--ZgYEZBhk',
                '8,343 ft'
            ),
            youtubeCamera(
                'eagle',
                'Eagle Lodge',
                'BH-9QONvk1A',
                '7,953 ft'
            ),
            youtubeCamera(
                'village',
                'The Village',
                'MwHWDokyUhw',
                '8,100 ft'
            )
        ]
    },
    {
        id: 'june',
        name: 'June Mountain',
        logo: 'js/images/resort/june.jpeg',
        website: 'https://www.junemountain.com/mountain-information/live-cams',

        cameras: [
            youtubeCamera(
                'chalet',
                'Chalet Cam',
                'itJI-3uiYkI',
                '8,681 ft'
            ),
            youtubeCamera(
                'patrol',
                'June Patrol Cam',
                '-U--7tKsSQU',
                '8,681 ft'
            ),
            youtubeCamera(
                'j3',
                'Chair J3 Cam',
                '-8keQPZV3rw',
                '9,215 ft'
            )
        ]
    },
    {
        id: 'bigbear',
        name: 'Big Bear Mountain Resort',
        logo: 'js/images/resort/bear.png',
        website: 'https://www.bigbearmountainresort.com/webcams',

        cameras: [
            youtubeCamera(
                'miracle-mile',
                'Snow Summit - Miracle Mile',
                '1sa8cuSm7dk'
            )
        ]
    },
    {
        id: 'mountainhigh',
        name: 'Mountain High',
        logo: 'js/images/resort/mthigh.jpeg',
        website: 'https://www.mthigh.com/',

        cameras: [
            youtubeCamera(
                'west-base',
                'West Base',
                'YcQT1a6K1Mo'
            )
        ]
    },
    {
        id: 'palisades',
        name: 'Palisades Tahoe',
        logo: 'js/images/resort/palisades.jpeg',
        website: 'https://www.palisadestahoe.com/mountain-information/webcams',

        cameras: [
            {
                id: 'high-camp',
                name: 'High Camp / Scope Cam',
                elevation: '8,200 ft',
                url: 'https://relay.ozolio.com/pub.api?cmd=embed&oid=EMB_EIFC0000015B'
            }
        ]
    }
];

let activeWebcam = null;
let selectedWebcamResort = null;


// =============================
// WEBCAM HOMEPAGE
// =============================

function webcamsHTML() {

    activeWebcam = null;
    selectedWebcamResort = null;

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
                        type="button"
                        class="resort-card"
                        onclick="showResortCameras('${resort.id}')">

                        <img
                            class="resort-logo"
                            src="${resort.logo}"
                            alt="${resort.name} logo"
                            loading="lazy"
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
// IMAGE FALLBACK SYSTEM
// =============================

function webcamImageFallback(img) {

    const next = img.dataset.fallback;

    if (next) {

        img.dataset.fallback = img.dataset.logo || '';
        img.dataset.logo = '';
        img.src = next;

    } else {

        img.hidden = true;

    }
}


// =============================
// WEBCAM PREVIEW
// =============================

function webcamPreviewHTML(resort, camera, index) {

    const image =
        camera.image ||
        camera.thumbnail ||
        resort.logo;

    const fallback = camera.image
        ? (camera.thumbnail || resort.logo)
        : (camera.thumbnail ? resort.logo : '');

    return `
        <button
            type="button"
            class="webcam-preview"
            aria-label="Watch ${camera.name} live"
            onclick="playWebcam('${resort.id}', ${index})">

            <img
                src="${image}"
                data-fallback="${fallback}"
                data-logo="${camera.image && camera.thumbnail ? resort.logo : ''}"
                alt="${camera.name} preview"
                loading="lazy"
                decoding="async"
                onerror="webcamImageFallback(this)"
            >

            <span class="webcam-play-icon">
                ▶
            </span>

            <span class="webcam-play-label">
                WATCH LIVE
            </span>

        </button>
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

    activeWebcam = null;
    selectedWebcamResort = resortId;

    display.innerHTML = `

        <div class="webcam-heading">

            <h2>${resort.name}</h2>

            <p>
                Select a camera to watch live.
                Preview images are not live video.
            </p>

        </div>

        <div class="webcam-grid">

            ${resort.cameras.map((camera, index) => `

                <article class="webcam-card">

                    <div class="webcam-card-header">

                        <h3>${camera.name}</h3>

                        <span>
                            ${camera.elevation || ''}
                        </span>

                    </div>

                    <div
                        class="webcam-player"
                        id="camera-${resort.id}-${index}">

                        ${webcamPreviewHTML(
                            resort,
                            camera,
                            index
                        )}

                    </div>

                    <button
                        type="button"
                        class="webcam-stop"
                        onclick="stopWebcam('${resort.id}', ${index})">

                        Stop Camera

                    </button>

                </article>

            `).join('')}

        </div>

        ${resort.cameras.length === 0 ? `

            <div class="info-box">
                Embedded cameras are not configured yet.
            </div>

        ` : ''}

        <p class="info-box">
            Streams may be offline or restricted by
            their provider. If a camera does not play,
            use the official source below.
        </p>

        <a
            class="webcam-source"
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


// =============================
// PLAY LIVE WEBCAM
// =============================

function playWebcam(resortId, cameraIndex) {

    if (selectedWebcamResort !== resortId) return;

    const resort = WEBCAM_RESORTS.find(
        item => item.id === resortId
    );

    const camera = resort?.cameras[cameraIndex];

    const player = document.getElementById(
        `camera-${resortId}-${cameraIndex}`
    );

    if (!camera || !player) return;

    // Stop the previously playing camera.

    if (activeWebcam) {

        stopWebcam(
            activeWebcam.resortId,
            activeWebcam.cameraIndex
        );

    }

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

    if (
        activeWebcam?.resortId !== resortId ||
        activeWebcam?.cameraIndex !== cameraIndex
    ) {
        return;
    }

    const resort = WEBCAM_RESORTS.find(
        item => item.id === resortId
    );

    const camera = resort?.cameras[cameraIndex];

    const player = document.getElementById(
        `camera-${resortId}-${cameraIndex}`
    );

    if (camera && player) {

        player.innerHTML = webcamPreviewHTML(
            resort,
            camera,
            cameraIndex
        );

    }

    activeWebcam = null;
}
