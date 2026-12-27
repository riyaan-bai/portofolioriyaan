import { initExperienceDetails } from "./accordion.js";
import { initExperienceSlider } from "./slider.js";

for (const carousel of document.querySelectorAll("[data-experience-carousel]")) {
    const details = initExperienceDetails(carousel);
    initExperienceSlider(carousel, details);
}
