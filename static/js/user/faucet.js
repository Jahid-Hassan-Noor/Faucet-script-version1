const faucetWait = document.getElementById("faucet-wait");
const timerFromModel = document.getElementById("timer-from-model");
const faucetTimer = document.getElementById("faucet-timer");
const currentTime = document.getElementById("current-time");
const buttonText = document.getElementById("button-text");
const claimButton = document.getElementById("claim-button");
const claimButtonStyleChange = document.querySelector(".claim__button");


const timerValue = timerFromModel.textContent;
const timerM = Math.floor((timerValue / 60) % 60);
const timerS = Math.floor(timerValue % 60);
faucetTimer.innerHTML = timerM + " : " + timerS;

setInterval(() => {
  const faucetWaitUnix = Math.floor(faucetWait.textContent);

  const now = new Date().getTime();
  const curTime = Math.floor(now / 1000);

  const diff = faucetWaitUnix - curTime;

  // const d = faucetWait / (1000 * 60 * 60 * 24) - ( now / ( 1000 * 60 * 60 * 24 ))
  // const h = faucetWait / (1000 * 60 * 60 * 24) - ( now / ( 1000 * 60 * 60 * 24 ))
  const m = Math.floor((faucetWaitUnix / 60 - curTime / 60) % 60);
  const s = Math.floor((faucetWaitUnix - curTime) % 60);
  currentTime.value = curTime;

  if (diff > 0) {
    claimButton.disabled = true;
    // claimButton.disabled = false ;
    buttonText.innerHTML = m + " : " + s;
  } else if (diff == 0) {
    window.location.reload();
  } else {
    claimButton.disabled = false;
    claimButtonStyleChange.style.cursor = "pointer";
  }
  console.log(diff);
}, 1000);

if (window.history.replaceState) {
  window.history.replaceState(null, null, window.location.href);
}

