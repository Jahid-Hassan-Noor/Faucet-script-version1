const ptcWait = document.getElementById("ptc-wait");
const claimButton = document.getElementById("claim-button");
const homeButton = document.getElementById("go-dashboard");

homeButton.style.display = "none";
let ptcWaitInt = parseInt(ptcWait.textContent);

let progress = setInterval(() => {
  ptcWaitInt--;

  const m = Math.floor((ptcWaitInt / 60 ) % 60);
  const s = Math.floor(ptcWaitInt % 60);

  if (ptcWaitInt > 0) {
    claimButton.disabled = true;
    claimButton.innerHTML = m + " : " + s;
  } else {
    clearInterval(progress);
    claimButton.innerHTML = "Collect";
    claimButton.disabled = false;
    claimButton.style.cursor = "pointer";
  }
}, 1000);

$('#go-dashboard').hide();

if (window.history.replaceState) {
  window.history.replaceState(null, null, window.location.href);
}

