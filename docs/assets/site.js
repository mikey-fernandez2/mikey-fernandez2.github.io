const video = document.querySelector("[data-video]");

if (video) {
  const play = video.querySelector("a");
  play.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();

    const player = document.createElement("iframe");
    player.src = `https://www.youtube-nocookie.com/embed/${video.dataset.video}?autoplay=1&playsinline=1`;
    player.title = "Dave Burke cuts paper with a prosthetic hand";
    player.allow = "autoplay; encrypted-media; picture-in-picture; web-share";
    player.allowFullscreen = true;
    video.replaceChildren(player);
    player.focus();
  });
}

const printButton = document.querySelector("[data-print]");

if (printButton) {
  printButton.hidden = false;
  printButton.addEventListener("click", () => window.print());
}
