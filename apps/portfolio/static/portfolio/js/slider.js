const ROTATION_INTERVAL = 5000;
const MANUAL_PAUSE = 8000;

export function initExperienceSlider(root, details) {
    const slides = [...root.querySelectorAll("[data-carousel-slide]")];
    if (slides.length < 2) {
        return;
    }

    const track = root.querySelector("[data-carousel-track]");
    const controls = root.querySelector("[data-carousel-controls]");
    const navigation = controls.querySelector("[data-carousel-navigation]");
    const previous = navigation.querySelector("[data-carousel-previous]");
    const next = navigation.querySelector("[data-carousel-next]");
    const dots = [...navigation.querySelectorAll("[data-carousel-dot]")];
    const rotation = controls.querySelector("[data-carousel-rotation]");
    const rotationLabel = rotation.querySelector("[data-rotation-label]");
    const status = root.querySelector("[data-carousel-status]");
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

    let currentIndex = 0;
    let rotationEnabled = !reducedMotion.matches;
    let hovering = false;
    let resumeAfter = 0;
    let timer;

    root.setAttribute("role", "group");
    root.setAttribute("aria-label", "Pengalaman pilihan");
    root.setAttribute("aria-roledescription", "karusel");
    for (const slide of slides) {
        slide.setAttribute("role", "group");
        slide.setAttribute("aria-roledescription", "slide");
    }

    function showSlide(index, announce = false) {
        const nextIndex = (index + slides.length) % slides.length;
        if (nextIndex !== currentIndex) {
            details.close();
        }
        currentIndex = nextIndex;

        slides.forEach((slide, position) => {
            slide.hidden = position !== currentIndex;
            if (position === currentIndex) {
                dots[position].setAttribute("aria-current", "true");
            } else {
                dots[position].removeAttribute("aria-current");
            }
        });

        if (announce) {
            const title = slides[currentIndex].querySelector("h3").textContent;
            status.textContent = `${title}. Slide ${currentIndex + 1} dari ${slides.length}.`;
        }
    }

    function canRotate() {
        const focused = document.activeElement;
        const keyboardFocus = focused !== rotation && root.contains(focused)
            && focused.matches(":focus-visible");
        return rotationEnabled && !document.hidden && !hovering && !keyboardFocus && !details.isOpen;
    }

    function scheduleRotation() {
        window.clearTimeout(timer);
        if (!canRotate()) {
            return;
        }

        const delay = Math.max(ROTATION_INTERVAL, resumeAfter - window.performance.now());
        timer = window.setTimeout(() => {
            if (canRotate()) {
                showSlide(currentIndex + 1);
                scheduleRotation();
            }
        }, delay);
    }

    function pauseAfterInteraction() {
        resumeAfter = window.performance.now() + MANUAL_PAUSE;
        scheduleRotation();
    }

    function selectSlide(index) {
        showSlide(index, true);
        pauseAfterInteraction();
    }

    function setRotation(enabled) {
        rotationEnabled = enabled;
        rotation.dataset.rotation = enabled ? "playing" : "paused";
        rotationLabel.textContent = enabled ? "Jeda otomatis" : "Putar otomatis";
        resumeAfter = 0;
        scheduleRotation();
    }

    previous.addEventListener("click", () => selectSlide(currentIndex - 1));
    next.addEventListener("click", () => selectSlide(currentIndex + 1));
    dots.forEach((dot, position) => {
        dot.addEventListener("click", () => selectSlide(position));
    });
    rotation.addEventListener("click", () => setRotation(!rotationEnabled));

    navigation.addEventListener("keydown", (event) => {
        if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) {
            return;
        }
        if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") {
            return;
        }

        event.preventDefault();
        selectSlide(currentIndex + (event.key === "ArrowLeft" ? -1 : 1));
        if (dots.includes(event.target)) {
            dots[currentIndex].focus();
        }
    });

    track.addEventListener("click", (event) => {
        if (event.target.closest("[data-experience-toggle]")) {
            pauseAfterInteraction();
        }
    });
    track.addEventListener("pointerenter", (event) => {
        if (event.pointerType !== "touch") {
            hovering = true;
            scheduleRotation();
        }
    });
    track.addEventListener("pointerleave", (event) => {
        if (event.pointerType !== "touch") {
            hovering = false;
            scheduleRotation();
        }
    });

    root.addEventListener("focusin", scheduleRotation);
    root.addEventListener("focusout", () => queueMicrotask(scheduleRotation));
    document.addEventListener("visibilitychange", scheduleRotation);
    reducedMotion.addEventListener("change", (event) => {
        if (event.matches) {
            setRotation(false);
        }
    });

    showSlide(0);
    controls.hidden = false;
    root.dataset.carouselReady = "true";
    setRotation(rotationEnabled);
}
