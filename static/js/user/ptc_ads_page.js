const ptcWait = document.getElementById("ptc-wait");
const ptcTimer = document.getElementById("ptc-timer");
const currentTime = document.getElementById("current-time");
const claimButton = document.getElementById("claim-button");
const homeButton = document.getElementById("go-dashboard");

homeButton.style.display = "none";

setInterval(() => {
  const ptcWaitUnix = Math.floor(ptcWait.textContent);

  const now = new Date().getTime();
  const curTime = Math.floor(now / 1000);

  const diff = ptcWaitUnix - curTime;

  // const d = ptcWait / (1000 * 60 * 60 * 24) - ( now / ( 1000 * 60 * 60 * 24 ))
  // const h = ptcWait / (1000 * 60 * 60 * 24) - ( now / ( 1000 * 60 * 60 * 24 ))
  const m = Math.floor((ptcWaitUnix / 60 - curTime / 60) % 60);
  const s = Math.floor((ptcWaitUnix - curTime) % 60);
  currentTime.value = curTime;

  if (diff > 0) {
    claimButton.disabled = true;
    // claimButton.disabled = false ;
    claimButton.innerHTML = m + " : " + s;
  } else if (diff == 0) {
    claimButton.innerHTML = "Collect";
  } else {
    claimButton.disabled = false;
    claimButton.style.cursor = "pointer";
  }
}, 1000);

$('#go-dashboard').hide();

if (window.history.replaceState) {
  window.history.replaceState(null, null, window.location.href);
}

