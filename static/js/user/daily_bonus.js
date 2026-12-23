const timerFromModel = document.getElementById("timer-from-model");
const claimButton = document.getElementById("claim_button");
const waitingText = document.getElementById("waiting_to_claim");
const currentTime = document.getElementById("current-time");
const timerVal = timerFromModel.textContent;

let timeLeftUnix = parseInt(timerVal);

let progress = setInterval(() => {

  timeLeftUnix--;

  if (timeLeftUnix > 0) {
    const timerH = Math.floor((timeLeftUnix / 3600) % 24);
    const timerM = Math.floor((timeLeftUnix / 60) % 60);
    const timerS = Math.floor(timeLeftUnix % 60);
    claimButton.style.display = "none";
    waitingText.style.display = "flex";
    claimButton.disabled = true;
    document.getElementById("hours").innerHTML = timerH;
    document.getElementById("minutes").innerHTML = timerM;
    document.getElementById("seconds").innerHTML = timerS;
  } else {
    clearInterval(progress);
    claimButton.style.display = "flex";
    waitingText.style.display = "none";
    claimButton.disabled = false;
    document.getElementById("hours").innerHTML = "0";
    document.getElementById("minutes").innerHTML = "0";
    document.getElementById("seconds").innerHTML = "0";
  }
}, 1000);

if (window.history.replaceState) {
  window.history.replaceState(null, null, window.location.href);
}