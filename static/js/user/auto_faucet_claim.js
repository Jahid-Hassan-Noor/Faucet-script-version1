const timerFromModel = document.getElementById("timer-from-model");
const auto_faucetWait = document.getElementById("auto_faucet-wait");
const tokensLeft = document.getElementById("tokens-left");
const tokenCost = document.getElementById("token-cost");
const auto_faucetTimer = document.getElementById("auto_faucet-timer");
const currentTime = document.getElementById("current-time");
const claimButton = document.getElementById("claim-button");
const buttonText = document.getElementById("button-text");

const faucetWaitValue = parseInt(auto_faucetWait.textContent);
const timerValue = parseInt(timerFromModel.textContent);
const tokensLeftValue = parseFloat(tokensLeft.textContent);
const tokenCostValue = parseFloat(tokenCost.textContent);

let progressBar = document.querySelector(".circular-progress");
let valueContainer = document.querySelector(".value-container");

let progressValue = 0;
let progressEndValue = 100;
let speed = timerValue * 10;

let progress = setInterval(() => {
  progressValue++;
  valueContainer.textContent = `${progressValue}%`;
  progressBar.style.background = `conic-gradient(
    #4d5bf9 ${progressValue * 3.6}deg,
    #aec7fa ${progressValue * 3.6}deg
    )`;

  if (progressValue == progressEndValue) {
    clearInterval(progress);
  }
}, speed);

setInterval(() => {
  const now = new Date().getTime();
  const curTime = Math.floor(now / 1000);
  currentTime.value = curTime;
  const claimLeft = Math.floor(tokensLeftValue / tokenCostValue);
  const totalClaimTime = claimLeft * timerValue;
  const estimatedTime = faucetWaitValue + totalClaimTime - curTime;
  const timerM = Math.floor((estimatedTime / 60) % 60);
  const timerS = Math.floor(estimatedTime % 60);
  auto_faucetTimer.innerHTML = timerM + " : " + timerS;
  const diff = faucetWaitValue - curTime + 1;

  console.log(diff)

  const m = Math.floor(((faucetWaitValue - curTime) / 60) % 60);
  const s = Math.floor((faucetWaitValue - curTime) % 60);

  if (diff > 0) {
    claimButton.disabled = true;
    buttonText.innerHTML = m + " : " + s;
  } else {
    claimButton.click();
    claimButton.disabled = false;
  }
}, 1000);

if (window.history.replaceState) {
  window.history.replaceState(null, null, window.location.href);
}
