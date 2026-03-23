function createBuilding(width, height, withSpire = false) {
    const building = document.createElement("div");
    building.className = "building";
    building.style.width = `${width}px`;
    building.style.height = `${height}px`;

    if (withSpire) {
        const spire = document.createElement("div");
        spire.className = "spire";
        building.appendChild(spire);
    }

    const windows = document.createElement("div");
    windows.className = "windows";

    const cols = Math.max(2, Math.floor(width / 14));
    const rows = Math.max(3, Math.floor((height - 20) / 16));
    const total = cols * rows;

    for (let i = 0; i < total; i++) {
        if (Math.random() > 0.42) {
            const w = document.createElement("span");
            w.className = "window";
            if (Math.random() > 0.82) {
                w.style.opacity = "0.25";
            }
            windows.appendChild(w);
        } else {
            const empty = document.createElement("span");
            empty.style.height = "6px";
            windows.appendChild(empty);
        }
    }

    building.appendChild(windows);
    return building;
}

function fillCityLayer(targetId, config) {
    const layer = document.getElementById(targetId);
    if (!layer) return;
    layer.innerHTML = "";

    let used = 0;
    const screenWidth = window.innerWidth + 220;

    while (used < screenWidth) {
        const width = Math.floor(config.minWidth + Math.random() * (config.maxWidth - config.minWidth));
        const height = Math.floor(config.minHeight + Math.random() * (config.maxHeight - config.minHeight));
        const withSpire = Math.random() < config.spireChance;
        const building = createBuilding(width, height, withSpire);
        layer.appendChild(building);
        used += width + 2;
    }
}

function buildCity() {
    fillCityLayer("cityBack", {
        minWidth: 34,
        maxWidth: 90,
        minHeight: 80,
        maxHeight: 220,
        spireChance: 0.06
    });

    fillCityLayer("cityMid", {
        minWidth: 42,
        maxWidth: 110,
        minHeight: 120,
        maxHeight: 320,
        spireChance: 0.10
    });

    fillCityLayer("cityFront", {
        minWidth: 48,
        maxWidth: 130,
        minHeight: 160,
        maxHeight: 420,
        spireChance: 0.14
    });
}

function buildStars() {
    const starLayer = document.getElementById("redStars");
    if (!starLayer) return;

    starLayer.innerHTML = "";
    const count = 26;

    for (let i = 0; i < count; i++) {
        const star = document.createElement("span");
        star.className = "red-star";
        star.style.left = `${Math.random() * 100}%`;
        star.style.top = `${Math.random() * 100}%`;
        const size = 6 + Math.random() * 8;
        star.style.width = `${size}px`;
        star.style.height = `${size}px`;
        star.style.opacity = `${0.18 + Math.random() * 0.28}`;
        star.style.animationDelay = `${Math.random() * 2}s`;
        star.style.transform = `rotate(${Math.random() * 40 - 20}deg)`;
        starLayer.appendChild(star);
    }
}

function setupUserMenu() {
    const userMenuButton = document.getElementById("userMenuButton");
    const userPopout = document.getElementById("userPopout");
    const userMenuWrap = document.getElementById("userMenuWrap");

    if (userMenuButton && userPopout && userMenuWrap) {
        userMenuButton.addEventListener("click", (e) => {
            e.stopPropagation();
            userPopout.classList.toggle("show");
        });

        document.addEventListener("click", (e) => {
            if (!userMenuWrap.contains(e.target)) {
                userPopout.classList.remove("show");
            }
        });
    }
}

function wrapTabLabels() {
    document.querySelectorAll(".persona-stack-tab").forEach(tab => {
        if (!tab.querySelector(".stack-main") || !tab.querySelector(".stack-shadow")) return;
    });
}

function setupCaptionToggles() {
    document.querySelectorAll(".caption-toggle").forEach(button => {
        const targetId = button.getAttribute("data-target");
        const caption = document.getElementById(targetId);
        if (!caption) return;

        const needsToggle = caption.scrollHeight > caption.clientHeight + 5 || caption.textContent.length > 180;

        if (!needsToggle) {
            button.style.display = "none";
            caption.classList.remove("collapsed");
            return;
        }

        button.addEventListener("click", () => {
            const isCollapsed = caption.classList.contains("collapsed");
            if (isCollapsed) {
                caption.classList.remove("collapsed");
                button.textContent = "See less";
            } else {
                caption.classList.add("collapsed");
                button.textContent = "See more";
            }
        });
    });
}

document.addEventListener("DOMContentLoaded", () => {
    wrapTabLabels();
    buildCity();
    buildStars();
    setupUserMenu();
    setupCaptionToggles();
});

window.addEventListener("resize", () => {
    buildCity();
});
