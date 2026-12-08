// Space Miner: Orbital Claim. The page works without this script; it adds the looping clips, the viewer for the
// screenshots and the trailer, and the entrances.
(function () {
  "use strict";

  const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // The top bar turns solid once the page is scrolled.
  const top = document.getElementById("top");
  const setTop = function () { top.classList.toggle("solid", window.scrollY > 24); };
  setTop();
  window.addEventListener("scroll", setTop, { passive: true });

  // Clips load and play only while on screen. A visitor who asked for less motion gets controls instead.
  const loops = document.querySelectorAll("video[data-loop]");
  if (calm) {
    loops.forEach(function (video) {
      if (!video.classList.contains("hero-video")) { video.controls = true; }
    });
  } else if ("IntersectionObserver" in window) {
    const watch = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        const video = entry.target;
        if (entry.isIntersecting) {
          video.play().catch(function () { video.controls = true; }); // Autoplay refused: let the visitor start it.
        } else {
          video.pause();
        }
      });
    }, { threshold: 0.25 });
    loops.forEach(function (video) { watch.observe(video); });
  }

  // Sections come in as they are reached.
  const reveals = document.querySelectorAll(".reveal");
  if (calm || !("IntersectionObserver" in window)) {
    reveals.forEach(function (part) { part.classList.add("in"); });
  } else {
    const enter = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          enter.unobserve(entry.target);
        }
      });
    }, { threshold: 0.18 });
    reveals.forEach(function (part) { enter.observe(part); });
  }

  // The viewer: one dialog for the screenshots, stepped with the arrows, and for the trailer.
  const viewer = document.getElementById("viewer");
  const stage = document.getElementById("viewer-stage");
  const shots = Array.prototype.slice.call(document.querySelectorAll("a[data-shot]"));
  let shown = -1;
  if (!viewer || typeof viewer.showModal !== "function") { return; } // The links still open the pictures.

  const clear = function () { while (stage.firstChild) { stage.removeChild(stage.firstChild); } };

  const showShot = function (index) {
    shown = (index + shots.length) % shots.length;
    const link = shots[shown];
    const picture = document.createElement("img");
    picture.src = link.href;
    picture.alt = link.querySelector("img").alt;
    clear();
    stage.appendChild(picture);
    viewer.classList.remove("single");
    if (!viewer.open) { viewer.showModal(); }
  };

  const showTrailer = function () {
    shown = -1;
    const film = document.createElement("video");
    film.src = "assets/video/trailer.mp4";
    film.poster = "assets/img/trailer.jpg";
    film.controls = true;
    film.autoplay = true;
    film.playsInline = true;
    clear();
    stage.appendChild(film);
    viewer.classList.add("single");
    if (!viewer.open) { viewer.showModal(); }
  };

  shots.forEach(function (link, index) {
    link.addEventListener("click", function (event) {
      event.preventDefault();
      showShot(index);
    });
  });
  document.querySelectorAll("[data-trailer]").forEach(function (button) {
    button.addEventListener("click", showTrailer);
  });
  viewer.querySelectorAll("[data-step]").forEach(function (button) {
    button.addEventListener("click", function () { showShot(shown + Number(button.dataset.step)); });
  });
  viewer.querySelector("[data-close]").addEventListener("click", function () { viewer.close(); });
  viewer.addEventListener("click", function (event) {
    if (event.target === viewer || event.target === stage) { viewer.close(); } // A click beside the picture.
  });
  viewer.addEventListener("keydown", function (event) {
    if (shown < 0) { return; }
    if (event.key === "ArrowRight") { showShot(shown + 1); }
    if (event.key === "ArrowLeft") { showShot(shown - 1); }
  });
  // Stops the trailer. The event comes late, so a viewer opened again in the meantime keeps what it shows.
  viewer.addEventListener("close", function () { if (!viewer.open) { clear(); } });
})();
