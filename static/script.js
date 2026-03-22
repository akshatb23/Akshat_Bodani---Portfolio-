// ===== TYPING ANIMATION =====
document.addEventListener("DOMContentLoaded", function () {
    const titles = [
        "AI & LLM Evaluation Specialist",
        "Web Developer",
        "B.Tech Graduate",
        "Problem Solver"
    ];

    const typingEl = document.getElementById("typingText");
    let titleIndex = 0;
    let charIndex = 0;
    let isDeleting = false;

    // Add cursor element
    const cursor = document.createElement("span");
    cursor.className = "cursor";
    typingEl.appendChild(cursor);

    function type() {
        const currentTitle = titles[titleIndex];

        if (!isDeleting) {
            // Typing
            typingEl.textContent = currentTitle.substring(0, charIndex + 1);
            typingEl.appendChild(cursor);
            charIndex++;

            if (charIndex === currentTitle.length) {
                isDeleting = true;
                setTimeout(type, 2000); // Pause before deleting
                return;
            }
            setTimeout(type, 80);
        } else {
            // Deleting
            typingEl.textContent = currentTitle.substring(0, charIndex - 1);
            typingEl.appendChild(cursor);
            charIndex--;

            if (charIndex === 0) {
                isDeleting = false;
                titleIndex = (titleIndex + 1) % titles.length;
                setTimeout(type, 400);
                return;
            }
            setTimeout(type, 40);
        }
    }

    // Start typing after a short delay
    setTimeout(type, 800);

    // ===== SCROLL FADE-IN ANIMATION =====
    const fadeEls = document.querySelectorAll(".fade-in");

    const observer = new IntersectionObserver(
        function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add("visible");
                }
            });
        },
        { threshold: 0.15 }
    );

    fadeEls.forEach(function (el) {
        observer.observe(el);
    });

    // ===== MOBILE NAV TOGGLE =====
    const navToggle = document.getElementById("navToggle");
    const navLinks = document.getElementById("navLinks");

    navToggle.addEventListener("click", function () {
        navLinks.classList.toggle("active");
    });

    // Close mobile menu when a link is clicked
    navLinks.querySelectorAll("a").forEach(function (link) {
        link.addEventListener("click", function () {
            navLinks.classList.remove("active");
        });
    });

    // ===== NAVBAR SCROLL EFFECT =====
    const navbar = document.getElementById("navbar");

    window.addEventListener("scroll", function () {
        if (window.scrollY > 50) {
            navbar.style.background = "rgba(10, 10, 15, 0.95)";
        } else {
            navbar.style.background = "rgba(10, 10, 15, 0.8)";
        }
    });

    // ===== SMOOTH SCROLL FOR NAV LINKS =====
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener("click", function (e) {
            e.preventDefault();
            var targetId = this.getAttribute("href");
            var targetEl = document.querySelector(targetId);
            if (targetEl) {
                targetEl.scrollIntoView({ behavior: "smooth", block: "start" });
            }
        });
    });

    // ===== EXPANDABLE CARDS (Click to expand/collapse) =====
    var expandables = document.querySelectorAll(".expandable");

    expandables.forEach(function (card) {
        card.addEventListener("click", function () {
            // Toggle the expanded class
            card.classList.toggle("expanded");

            // Update the hint text
            var hint = card.querySelector(".expand-hint");
            if (hint) {
                if (card.classList.contains("expanded")) {
                    hint.textContent = "Click to collapse \u25b4";
                } else {
                    hint.textContent = "Click to expand \u25be";
                }
            }
        });
    });
});
