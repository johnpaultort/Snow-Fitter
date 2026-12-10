function playSnowIntro() {

    // Respect reduced-motion preferences.

    if (
        window.matchMedia(
            '(prefers-reduced-motion: reduce)'
        ).matches
    ) {
        return;
    }

    // Only play once per browser session.

    try {

        if (sessionStorage.getItem('snowIntroPlayed')) {
            return;
        }

        sessionStorage.setItem('snowIntroPlayed', 'true');

    } catch (error) {
        // Continue if browser storage is unavailable.
    }

    const overlay = document.createElement('div');

    overlay.id = 'snow-intro';

    overlay.setAttribute('aria-hidden', 'true');

    overlay.innerHTML = `

        <canvas id="snow-canvas"></canvas>

        <div class="intro-content">

            <svg class="intro-mountain"
                 viewBox="0 0 100 60">

                <path
                    d="M5 55 L35 5 L55 35 L70 15 L95 55 Z"
                    fill="none"
                    stroke="currentColor"
                    stroke-width="2"
                />

            </svg>

            <h1>SNOW FITTER</h1>

            <p>BUILT FOR THE MOUNTAINS</p>

        </div>

    `;

    document.body.appendChild(overlay);

    const canvas = document.getElementById('snow-canvas');
    const ctx = canvas.getContext('2d');

    if (!ctx) {
        overlay.remove();
        return;
    }

    let width;
    let height;
    let animationId;
    let previousTime = performance.now();

    function resize() {

        width = window.innerWidth;
        height = window.innerHeight;

        const dpr = Math.min(
            window.devicePixelRatio || 1,
            2
        );

        canvas.width = width * dpr;
        canvas.height = height * dpr;

        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    resize();

    window.addEventListener('resize', resize);

    const snowflakes = [];

    const flakeCount = width < 650 ? 80 : 160;

    for (let i = 0; i < flakeCount; i++) {

        snowflakes.push({

            x: Math.random() * width,
            y: Math.random() * height,

            radius: Math.random() * 2.5 + 0.5,

            speed: Math.random() * 90 + 30,

            drift: Math.random() * 30 - 15,

            opacity: Math.random() * 0.7 + 0.3

        });
    }

    function animateSnow(time) {

        const delta = Math.min(
            (time - previousTime) / 1000,
            0.05
        );

        previousTime = time;

        ctx.clearRect(0, 0, width, height);

        snowflakes.forEach(flake => {

            ctx.beginPath();

            ctx.arc(
                flake.x,
                flake.y,
                flake.radius,
                0,
                Math.PI * 2
            );

            ctx.fillStyle =
                `rgba(255,255,255,${flake.opacity})`;

            ctx.fill();

            flake.y += flake.speed * delta;
            flake.x += flake.drift * delta;

            if (flake.y > height + 5) {

                flake.y = -5;
                flake.x = Math.random() * width;

            }

            if (flake.x > width + 5) {
                flake.x = -5;
            }

            if (flake.x < -5) {
                flake.x = width + 5;
            }

        });

        animationId = requestAnimationFrame(animateSnow);
    }

    animationId = requestAnimationFrame(animateSnow);

    // Begin fading out after two seconds.

    setTimeout(() => {

        overlay.classList.add('intro-hidden');

        setTimeout(() => {

            cancelAnimationFrame(animationId);

            window.removeEventListener('resize', resize);

            overlay.remove();

        }, 600);

    }, 2000);
}