function setExpanded(button, panel, expanded) {
    button.setAttribute("aria-expanded", String(expanded));
    panel.toggleAttribute("inert", !expanded);
}

export function initExperienceDetails(root) {
    let openButton = null;
    let openPanel = null;

    function close() {
        if (openButton) {
            setExpanded(openButton, openPanel, false);
            openButton = null;
            openPanel = null;
        }
    }

    for (const button of root.querySelectorAll("[data-experience-toggle]")) {
        const panel = document.getElementById(button.getAttribute("aria-controls"));
        if (!panel) {
            continue;
        }

        setExpanded(button, panel, false);
        button.hidden = false;

        button.addEventListener("click", () => {
            const wasOpen = button === openButton;
            close();
            if (!wasOpen) {
                openButton = button;
                openPanel = panel;
                setExpanded(button, panel, true);
            }
        });
    }

    return {
        close,
        get isOpen() {
            return openButton !== null;
        },
    };
}
